#!/usr/bin/env python3
#20261205_kpopmodder: Align reviewed English wording above immutable RT56 source contracts without changing geographic IDs.
"""Reproduce the scoped English alignment and its exact reversible provenance."""

from __future__ import annotations

import argparse
from collections import Counter
import csv
from functools import lru_cache
import hashlib
import io
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
LOCK = ROOT / 'tools/hok_english_alignment_lock.json'
CAPSULE = 'docs/upstream/hok-english-alignment-20261205'
PATHS = frozenset('localisation/english/' + name + '_l_english.yml' for name in (
    'HOK_KOR_state_split', 'HOK_KOR_research_network', 'HOK_KOR_chinese_government',
    'HOK_KOR_industry_expansion', 'HOK_KOR_civil_nuclear_research',
    'HOK_KOR_cndp_state_development', 'HOK_KOR_democratic_arsenal',
    'HOK_KOR_democratic_support', 'HOK_KOR_resource_prospecting',
    'HOK_KOR_democratic_intelligence', 'HOK_KOR_mio_specializations',
    'HOK_KOR_raids', 'HOK_KOR_soyang_water_gates',
    'HOK_KOR_democratic_expansion', 'korea_focus',
))
ROW = re.compile(r'(?m)^([ \t]*([A-Za-z0-9_.-]+):(\d*)[ \t]+")((?:[^"\\\r\n]|\\[^\r\n])*)("[ \t]*(?:#[^\r\n]*)?\r?$)')
TOKENS = re.compile(r'\$[^$\r\n]+\$|\[[^\]\r\n]+\]|§.|£[A-Za-z0-9_]+|@[A-Z][A-Z0-9]{2}|\\[nrt"\\]')


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def name_of(relative: str | Path) -> str:
    path = Path(str(relative).replace('\\', '/'))
    if path.is_absolute():
        path = path.resolve().relative_to(ROOT.resolve())
    if '..' in path.parts:
        raise ValueError('English alignment path escapes the repository')
    name = path.as_posix()
    return next((known for known in PATHS if known.casefold() == name.casefold()), name)


@lru_cache(maxsize=1)
def lock() -> dict:
    config = json.loads(LOCK.read_text(encoding='utf-8'))
    if (config.get('format') != 1 or config.get('revision') != '2026-12-05-english-alignment-v1'
            or config.get('snapshot') != CAPSULE or set(config.get('outputs', {})) != PATHS
            or sum(len(row['edits']) for row in config['outputs'].values()) != 123
            or config.get('translation_source', {}).get('head') != '8f12d08001b99758dbb725fbf4476b6a61447909'
            or config.get('rt56_manifest') != '5733458096425594575'):
        raise ValueError('Unreviewed English alignment source or inventory')
    return config


def frozen(record: dict) -> bytes:
    relative = Path(record['snapshot'])
    base = (ROOT / CAPSULE).resolve()
    path = base / relative
    if relative.is_absolute() or '..' in relative.parts or not path.resolve().is_relative_to(base):
        raise ValueError('English alignment snapshot escapes its capsule')
    for part in (path, *path.parents):
        if part == base.parent:
            break
        if part.is_symlink() or getattr(part, 'is_junction', lambda: False)():
            raise ValueError('Linked English alignment snapshot is not allowed')
    data = path.read_bytes()
    if len(data) != record['size'] or sha(data) != record['sha256']:
        raise ValueError('English alignment snapshot drift: ' + record['snapshot'])
    return data


def previous_bytes(relative: str | Path) -> bytes:
    return frozen(lock()['outputs'][name_of(relative)]['before'])


def output_path(relative: str) -> Path:
    path = ROOT / relative
    if not path.resolve().is_relative_to(ROOT.resolve()):
        raise ValueError('English alignment output escapes the repository: ' + relative)
    for part in (path, *path.parents):
        if part == ROOT.parent:
            break
        if part.is_symlink() or getattr(part, 'is_junction', lambda: False)():
            raise ValueError('Linked English alignment output: ' + relative)
    return path


@lru_cache(maxsize=1)
def build_outputs() -> dict[str, bytes]:
    config = lock()
    for relative, digest in config['preserved_locks'].items():
        if sha((ROOT / relative).read_bytes()) != digest:
            raise ValueError('Historical English alignment source lock changed: ' + relative)
    for record in config['inputs'].values():
        frozen(record)
    outputs = {}
    for name, record in config['outputs'].items():
        before = previous_bytes(name)
        if not before.startswith(b'\xef\xbb\xbfl_english:'):
            raise ValueError('English alignment BOM/header drift: ' + name)
        korean_name = name.replace('/english/', '/korean/').replace('_l_english.yml', '_l_korean.yml')
        entries = lambda raw: {row[2]: (row[3], row[4]) for row in ROW.finditer(raw.decode('utf-8-sig'))}
        general_english = entries(frozen(config['inputs']['translation/' + name]))
        general_korean = entries(frozen(config['inputs']['general-korean/' + korean_name]))
        rt56_korean = entries(frozen(config['preserved_korean'][korean_name]))
        for key, edit in record['edits'].items():
            source_version, source_value = general_english[key]
            if source_version != edit['version']:
                raise ValueError('English alignment source version changed: ' + key)
            if edit['basis'] == 'identical-current-Korean-source':
                if general_korean[key] != rt56_korean[key] or edit['after'] != source_value:
                    raise ValueError('English alignment shared source/wording drift: ' + key)
            elif (edit['basis'] != 'reviewed-RT56-Gangwon-STATE_1144-adaptation'
                    or key != 'HOK_KOR_air_research_network_tt'
                    or source_value.count('$STATE_1029$') != 1
                    or edit['after'] != source_value.replace('$STATE_1029$', '$STATE_1144$')
                    or general_korean[key][0] != rt56_korean[key][0]
                    or general_korean[key][1].replace('$STATE_1029$', '$STATE_1144$') != rt56_korean[key][1]):
                raise ValueError('English alignment RT56 adaptation drift: ' + key)
        seen = set()

        def replace(row: re.Match) -> str:
            edit = record['edits'].get(row[2])
            if edit is None:
                return row[0]
            if row[2] in seen or row[3] != edit['version'] or row[4] != edit['before']:
                raise ValueError('English alignment key/version/ancestor drift: ' + row[2])
            seen.add(row[2])
            if edit['before'] == edit['after'] or re.search('[\uac00-\ud7a3]', edit['after']):
                raise ValueError('Invalid English alignment translation: ' + row[2])
            if Counter(TOKENS.findall(edit['before'])) != Counter(TOKENS.findall(edit['after'])):
                raise ValueError('English alignment protected tokens changed: ' + row[2])
            return row[1] + edit['after'] + row[5]

        output = ROW.sub(replace, before.decode('utf-8-sig')).encode('utf-8-sig')
        if seen != record['edits'].keys() or sha(output) != record['sha256'] or len(output) != record['size']:
            raise ValueError('English alignment generated output drift: ' + name)
        outputs[name] = output
    return outputs


def historical_bytes(relative: str | Path, data: bytes) -> bytes:
    """Reverse only the complete, hash-proven final English file, never unknown edits."""
    #20261206_kpopmodder: Reverse only the checked later prose file before preserving the unchanged English alignment ancestor.
    from upstream_prose_update import historical_bytes as prose_historical
    data = prose_historical(relative, data)
    name = name_of(relative)
    if name in PATHS and sha(data) == lock()['outputs'][name]['sha256']:
        if data != build_outputs()[name]:
            raise ValueError('English alignment final proof failed: ' + name)
        return previous_bytes(name)
    return data


def finalize_one(relative: str | Path, data: bytes) -> bytes:
    #20261206_kpopmodder: Keep narrative prose terminal for its four paths, including Korean and royal files outside this alignment family.
    from upstream_prose_update import finalize_one as prose_finalize, historical_bytes as prose_historical
    data = prose_historical(relative, data)
    name = name_of(relative)
    if name not in PATHS:
        return prose_finalize(relative, data)
    expected = build_outputs()[name]
    if data not in (previous_bytes(name), expected):
        raise ValueError('Unreviewed English alignment predecessor: ' + name)
    return prose_finalize(relative, expected)


def verify_korean() -> None:
    #20261206_kpopmodder: Retain the historical Korean preservation proof beneath the separately checked selected prose update.
    from upstream_prose_update import historical_bytes as prose_historical
    for name, record in lock()['preserved_korean'].items():
        if prose_historical(name, (ROOT / name).read_bytes()) != frozen(record):
            raise ValueError('English alignment changed its Korean source: ' + name)


def preflight() -> list[tuple[Path, bytes]]:
    verify_korean()
    #20261206_kpopmodder: Treat only exact prose successors as the recorded alignment bytes during this ancestor's read-only check.
    from upstream_prose_update import historical_bytes as prose_historical
    pending = []
    for name, expected in build_outputs().items():
        path = output_path(name)
        current = prose_historical(name, path.read_bytes())
        if current not in (previous_bytes(name), expected):
            raise ValueError('Independently changed English alignment output: ' + name)
        if current != expected:
            pending.append((path, expected))
    return pending


def expected_ledger() -> bytes:
    config = lock()
    baseline = frozen(config['ledger_before'])
    reader = csv.DictReader(io.StringIO(baseline.decode('utf-8'), newline=''))
    fields = reader.fieldnames
    lines, chunks, seen = baseline.splitlines(keepends=True), [], set()
    if fields is None:
        raise ValueError('English alignment ledger schema is absent')
    chunks.append(lines[0])
    cursor = reader.line_num
    for row in reader:
        raw = b''.join(lines[cursor:reader.line_num])
        cursor = reader.line_num
        name = row['output_path']
        record = config['outputs'].get(name)
        if record is None:
            chunks.append(raw)
            continue
        if (name in seen or row['integration_class'] != record['classification']
                or row['output_sha256'].lower() != record['before']['sha256']):
            raise ValueError('English alignment ledger predecessor drift: ' + name)
        seen.add(name)
        row['output_sha256'] = record['sha256']
        row['reason'] += ('; 2026-12-05 reviewed British English alignment: '
                          'tools/hok_english_alignment_lock.json; general wording with '
                          'RT56 geographic references retained; original authorship retained')
        stream = io.StringIO(newline='')
        csv.DictWriter(stream, fieldnames=fields, lineterminator='\n').writerow(row)
        chunks.append(stream.getvalue().encode('utf-8'))
    if seen != PATHS:
        raise ValueError('English alignment ledger is missing reviewed rows')
    return b''.join(chunks)


def historical_ledger_bytes(data: bytes) -> bytes:
    #20261206_kpopmodder: Remove the exact later four-row overlay before tracing alignment/photo provenance.
    from upstream_prose_update import historical_ledger_bytes as prose_historical_ledger
    data = prose_historical_ledger(data)
    return frozen(lock()['ledger_before']) if data == expected_ledger() else data


def ledger_bytes(data: bytes) -> bytes:
    #20261206_kpopmodder: Replay only the checked prose overlay after preserving this alignment's original 15 rows.
    from upstream_prose_update import historical_ledger_bytes as prose_historical_ledger, ledger_bytes as prose_ledger
    data = prose_historical_ledger(data)
    expected = expected_ledger()
    if data not in (frozen(lock()['ledger_before']), expected):
        raise ValueError('English alignment ledger refuses unrelated row changes')
    return prose_ledger(expected)


def apply_sources() -> int:
    """Check all files first; update registered fragments and the five direct outputs."""
    preflight()
    outputs = build_outputs()
    pending = []
    generated = set()
    for relative, record in lock()['parts'].items():
        path = output_path(relative)
        before, after = frozen(record['before']), frozen(record['after'])
        if path.read_bytes() not in (before, after):
            raise ValueError('Independently changed English alignment fragment: ' + relative)
        if path.read_bytes() != after:
            pending.append((path, after))
        generated.add(record['output'])
    for name, expected in outputs.items():
        if name not in generated and (ROOT / name).read_bytes() != expected:
            pending.append((ROOT / name, expected))
    for path, payload in pending:
        path.write_bytes(payload)
    return len(pending)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--check', action='store_true')
    mode.add_argument('--apply', action='store_true', help='Update registered fragments/direct files; then run build_runtime.py --write')
    mode.add_argument('--ledger-check', action='store_true')
    mode.add_argument('--ledger-apply', action='store_true')
    args = parser.parse_args()
    try:
        if args.apply:
            written = apply_sources()
            print(f'PASS English alignment sources: {written} fragment/direct files written; run build_runtime.py --write')
            return 0
        pending = preflight()
        if pending:
            raise ValueError('English alignment runtime is stale: ' + ', '.join(p.relative_to(ROOT).as_posix() for p, _ in pending))
        if args.ledger_check or args.ledger_apply:
            path = output_path(lock()['ledger_path'])
            expected = ledger_bytes(path.read_bytes())
            if args.ledger_apply:
                if path.read_bytes() != expected:
                    path.write_bytes(expected)
            elif path.read_bytes() != expected:
                raise ValueError('English alignment ledger is stale')
        print('PASS English alignment: 15 exact outputs, 123 values; Korean, tokens and historical locks retained')
        return 0
    except (OSError, RuntimeError, ValueError, KeyError, TypeError) as error:
        print('ERROR: ' + str(error), file=sys.stderr)
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
