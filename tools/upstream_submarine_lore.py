#!/usr/bin/env python3
#20261209_kpopmodder: Preserve the selected Korean naval procurement narrative and its English translation.
"""Exact one-key bilingual narrative successor; gameplay and historical pins stay intact."""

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
LOCK_NAME = 'tools/hok_submarine_lore_lock.json'
CAPSULE = 'docs/upstream/hok-submarine-lore-20261209'
KEY = 'kor_events.5.d'
LEDGER = 'docs/audits/2026-09-06-production-file-classification.csv'
LANGUAGES = ('english', 'korean')
OUTPUTS = {f'localisation/{lang}/korea_event_l_{lang}.yml': lang for lang in LANGUAGES}
PARTS = {
    f'src/runtime/presentation/localisation/{lang}/korea_event_l_{lang}/{leaf}': (lang, kind)
    for lang in LANGUAGES for leaf, kind in (
        ('header_and_provenance/000.part', 'header'), ('country_events/001.part', 'body'))
}
DONOR_FILES = frozenset((
    *OUTPUTS,
    *(f'src/runtime/presentation/localisation/{lang}/korea_event_l_{lang}/header_and_provenance/000.part'
      for lang in LANGUAGES),
    'src/runtime/presentation/localisation/shared/korea_event/country_events/001.part',
    'docs/incidents/2026-12-04-korean-submarine-reinforcements.md',
))
COMMENT = '#20261209_kpopmodder: Add the German submarine procurement background while preserving existing event prose and gameplay.'
ROW = re.compile(r'(?m)^([ \t]*([A-Za-z0-9_.-]+):(\d*)[ \t]+")((?:[^"\\\r\n]|\\[^\r\n])*)("[ \t]*(?:#[^\r\n]*)?\r?$)')
TOKENS = re.compile(r'\$[^$\r\n]+\$|\[[^\]\r\n]+\]|§.|£[A-Za-z0-9_]+|@[A-Z][A-Z0-9]{2}|\\[nrt"\\]')


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def checked_path(base: Path, relative: str) -> Path:
    part = Path(relative)
    path = base / part
    if part.is_absolute() or '..' in part.parts or not path.resolve().is_relative_to(base.resolve()):
        raise ValueError('Submarine lore path escapes its root')
    for item in (path, *path.parents):
        if item == base.parent:
            break
        if item.is_symlink() or getattr(item, 'is_junction', lambda: False)():
            raise ValueError('Linked submarine lore path is not allowed')
    return path


def name_of(relative: str | Path) -> str:
    path = Path(str(relative).replace('\\', '/'))
    if path.is_absolute():
        path = path.relative_to(ROOT)
    if '..' in path.parts:
        raise ValueError('Submarine lore path escapes the repository')
    name = path.as_posix()
    return next((item for item in OUTPUTS if item.casefold() == name.casefold()), name)


@lru_cache(maxsize=1)
def lock() -> dict:
    config = json.loads(checked_path(ROOT, LOCK_NAME).read_text(encoding='utf-8'))
    if (config.get('format') != 1 or config.get('revision') != '2026-12-09-submarine-lore-v1'
            or config.get('snapshot') != CAPSULE or config.get('key') != KEY
            or config.get('source_commit') != '8847671d58b9f40c46fd43b2cdaa6147b306d3a2'
            or config.get('source_kind') != 'reviewed-commit-snapshot'
            or config.get('ledger_path') != LEDGER or config.get('comment') != COMMENT
            or set(config.get('outputs', {})) != set(OUTPUTS)
            or set(config.get('parts', {})) != set(PARTS)
            or set(config.get('sources', {})) != DONOR_FILES):
        raise ValueError('Unreviewed submarine lore source or output inventory')
    return config


def frozen(record: dict) -> bytes:
    data = checked_path(checked_path(ROOT, CAPSULE), record['snapshot']).read_bytes()
    if sha(data) != record['sha256'] or len(data) != record['size']:
        raise ValueError('Submarine lore snapshot drift: ' + record['snapshot'])
    return data


def entry(data: bytes) -> tuple[str, str]:
    rows = [(row[3], row[4]) for row in ROW.finditer(data.decode('utf-8-sig')) if row[2] == KEY]
    if len(rows) != 1:
        raise ValueError('Submarine lore description key is missing or duplicated')
    return rows[0]


def rewrite(data: bytes, language: str, kind: str) -> bytes:
    config = lock()['outputs'][next(name for name, lang in OUTPUTS.items() if lang == language)]
    text = data.decode('utf-8-sig')
    if COMMENT in text:
        raise ValueError('Submarine lore predecessor already contains the contribution note')
    if kind in ('body', 'output'):
        seen = []
        def replace(row: re.Match) -> str:
            if row[2] != KEY:
                return row[0]
            if (row[3], row[4]) != (config['version'], config['before_value']):
                raise ValueError('Submarine lore predecessor wording or version changed')
            seen.append(KEY)
            ending = '\r\n' if row[0].endswith('\r') else '\n'
            return COMMENT + ending + row[1] + config['after_value'] + row[5]
        text = ROW.sub(replace, text)
        if seen != [KEY]:
            raise ValueError('Submarine lore changed-key inventory drift')
    if kind in ('header', 'output'):
        end = text.find('\n') + 1
        if end <= 0 or text[:end].rstrip('\r\n') != f'l_{language}:':
            raise ValueError('Submarine lore locale header changed')
        ending = '\r\n' if text[:end].endswith('\r\n') else '\n'
        text = text[:end] + COMMENT + ending + text[end:]
    return text.encode('utf-8-sig' if data.startswith(b'\xef\xbb\xbf') else 'utf-8')


@lru_cache(maxsize=1)
def build_outputs() -> dict[str, bytes]:
    config = lock()
    if sha(checked_path(ROOT, 'src/runtime_manifest.json').read_bytes()) != config['runtime_manifest_sha256']:
        raise ValueError('Submarine lore assembly manifest changed')
    for relative, digest in config['preserved_locks'].items():
        if sha(checked_path(ROOT, relative).read_bytes()) != digest:
            raise ValueError('Historical source lock changed: ' + relative)
    manifest = json.loads(frozen(config['source_manifest']).decode('utf-8'))
    if (manifest['source_commit'] != config['source_commit']
            or manifest['source_kind'] != config['source_kind']
            or manifest['source_root'] != config['source_root']
            or manifest['rt56_manifest'] != config['rt56_manifest']
            or manifest['preserved_locks'] != config['preserved_locks']
            or set(manifest['selected_donor_files']) != DONOR_FILES):
        raise ValueError('Submarine lore source manifest metadata drift')
    for name, record in config['sources'].items():
        source = frozen(record)
        if manifest['selected_donor_files'][name] != {'sha256': sha(source), 'size': len(source)}:
            raise ValueError('Submarine lore selected source manifest drift: ' + name)
    korean = config['outputs'][next(name for name, lang in OUTPUTS.items() if lang == 'korean')]
    for language in LANGUAGES:
        donor = frozen(config['sources'][f'localisation/{language}/korea_event_l_{language}.yml'])
        if entry(donor) != (korean['version'], korean['after_value']):
            raise ValueError('Submarine lore Korean narrative differs from its selected donor source')
    translated = frozen(config['english_paragraph']).decode('utf-8').rstrip('\r\n')
    result = {}
    for name, language in OUTPUTS.items():
        record = config['outputs'][name]
        paragraph, anchor = record['paragraph'], record['anchor']
        if (record['language'] != language or record['before_value'].count(anchor) != 1
                or record['after_value'] != record['before_value'].replace(anchor, paragraph + r'\n\n' + anchor, 1)
                or Counter(TOKENS.findall(record['after_value'])) != Counter(TOKENS.findall(record['before_value'])) + Counter({r'\n': 2})
                or (language == 'english' and (paragraph != translated or re.search('[\uac00-\ud7a3]', paragraph)))
                or re.findall(r'\d+', paragraph) != (['10'] if language == 'korean' else [])):
            raise ValueError('Submarine lore changes more than the reviewed count-free paragraph: ' + language)
        before = frozen(record['before'])
        if entry(before) != (record['version'], record['before_value']):
            raise ValueError('Submarine lore frozen predecessor metadata drift: ' + name)
        data = rewrite(before, language, 'output')
        if sha(data) != record['sha256'] or len(data) != record['size']:
            raise ValueError('Submarine lore final byte contract changed: ' + name)
        result[name] = data
    for name, (language, kind) in PARTS.items():
        record = config['parts'][name]
        data = rewrite(frozen(record['before']), language, kind)
        if (record['language'] != language or record['kind'] != kind
                or sha(data) != record['sha256'] or len(data) != record['size']):
            raise ValueError('Submarine lore editable fragment contract changed: ' + name)
    return result


def historical_bytes(relative: str | Path, data: bytes) -> bytes:
    #20261210_kpopmodder: Reverse the exact history-registration successor before checking the unchanged narrative ancestry.
    from upstream_submarine_history import historical_bytes as history_historical
    data = history_historical(relative, data)
    name = name_of(relative)
    if name in OUTPUTS and sha(data) == lock()['outputs'][name]['sha256']:
        if data != build_outputs()[name]:
            raise ValueError('Submarine lore final proof failed: ' + name)
        return frozen(lock()['outputs'][name]['before'])
    return data


def finalize_one(relative: str | Path, data: bytes) -> bytes:
    from upstream_submarine_history import finalize_one as history_finalize
    name = name_of(relative)
    if name not in OUTPUTS:
        return history_finalize(relative, data)
    expected = build_outputs()[name]
    if data not in (frozen(lock()['outputs'][name]['before']), expected):
        raise ValueError('Unreviewed submarine lore predecessor: ' + name)
    return history_finalize(relative, expected)


@lru_cache(maxsize=1)
def original_expected_ledger() -> bytes:
    config = lock()
    baseline = frozen(config['ledger_before'])
    outputs = build_outputs()
    reader = csv.DictReader(io.StringIO(baseline.decode('utf-8'), newline=''))
    fields = reader.fieldnames
    if fields is None:
        raise ValueError('Submarine lore provenance schema is absent')
    lines, cursor, seen = baseline.splitlines(keepends=True), reader.line_num, set()
    chunks = [b''.join(lines[:cursor])]
    for row in reader:
        raw, cursor = b''.join(lines[cursor:reader.line_num]), reader.line_num
        name = row['output_path']
        if name not in OUTPUTS:
            chunks.append(raw)
            continue
        record = config['outputs'][name]
        if (name in seen or row['integration_class'] != record['classification']
                or row['output_sha256'].lower() != record['before']['sha256']):
            raise ValueError('Submarine lore provenance predecessor changed: ' + name)
        seen.add(name)
        row['output_sha256'] = record['sha256'].upper()
        row['reason'] += ('; 2026-12-09 one-key bilingual submarine procurement narrative: '
                          + LOCK_NAME + '; source=' + config['source_commit']
                          + '; selected commit; existing prose, HOK authorship and historical pins retained')
        stream = io.StringIO(newline='')
        csv.DictWriter(stream, fieldnames=fields, lineterminator='\n').writerow(row)
        chunks.append(stream.getvalue().encode('utf-8'))
    if seen != set(OUTPUTS):
        raise ValueError('Submarine lore provenance rows are missing')
    return b''.join(chunks)


def historical_ledger_bytes(data: bytes) -> bytes:
    from upstream_submarine_history import historical_ledger_bytes as history_historical_ledger
    data = history_historical_ledger(data)
    return frozen(lock()['ledger_before']) if data == original_expected_ledger() else data


def expected_ledger() -> bytes:
    from upstream_submarine_history import ledger_bytes as history_ledger
    return history_ledger(original_expected_ledger())


def ledger_bytes(data: bytes) -> bytes:
    #20261210_kpopmodder: Keep the two history-registration rows through all earlier provenance chains.
    from upstream_submarine_history import historical_ledger_bytes as history_historical_ledger, ledger_bytes as history_ledger
    data = history_historical_ledger(data)
    expected = original_expected_ledger()
    if data not in (frozen(lock()['ledger_before']), expected):
        raise ValueError('Submarine lore refuses unrelated provenance changes')
    return history_ledger(expected)


def apply_sources() -> int:
    outputs = build_outputs()
    pending = []
    for name, expected in outputs.items():
        if checked_path(ROOT, name).read_bytes() not in (frozen(lock()['outputs'][name]['before']), expected):
            raise ValueError('Independently changed submarine lore output: ' + name)
    for name, (language, kind) in PARTS.items():
        record = lock()['parts'][name]
        path = checked_path(ROOT, name)
        before = frozen(record['before'])
        expected = rewrite(before, language, kind)
        if path.read_bytes() not in (before, expected):
            raise ValueError('Independently changed submarine lore fragment: ' + name)
        if path.read_bytes() != expected:
            pending.append((path, expected))
    for path, data in pending:
        path.write_bytes(data)
    return len(pending)


def verify_runtime() -> None:
    for name, expected in build_outputs().items():
        if checked_path(ROOT, name).read_bytes() != expected:
            raise ValueError('Submarine lore runtime is stale: ' + name)
    for name, (language, kind) in PARTS.items():
        if checked_path(ROOT, name).read_bytes() != rewrite(frozen(lock()['parts'][name]['before']), language, kind):
            raise ValueError('Submarine lore editable fragment is stale: ' + name)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--check', action='store_true')
    mode.add_argument('--apply-sources', action='store_true', help='Preflight six current files, then write only the four registered fragments')
    mode.add_argument('--ledger-check', action='store_true')
    mode.add_argument('--ledger-apply', action='store_true')
    args = parser.parse_args()
    try:
        if args.apply_sources:
            count = apply_sources()
            print(f'PASS submarine lore source transition: {count} of four fragments written; assemble with build_runtime.py --write before --check')
            return 0
        verify_runtime()
        if args.ledger_check or args.ledger_apply:
            path = checked_path(ROOT, LEDGER)
            current = path.read_bytes()
            expected = ledger_bytes(current)
            if args.ledger_apply and current != expected:
                path.write_bytes(expected)
            elif not args.ledger_apply and current != expected:
                raise ValueError('Submarine lore provenance is stale')
        print('PASS Korean naval narrative: one bilingual key, four fragments, two outputs and two provenance rows; gameplay and earlier pins retained')
        print('RUNTIME NOT PROVEN: actual event UI, language/load priority and save/load.')
        return 0
    except (OSError, ValueError, KeyError, TypeError) as error:
        print('ERROR: ' + str(error), file=sys.stderr)
        return 1


if __name__ == '__main__':
    raise SystemExit(main())

