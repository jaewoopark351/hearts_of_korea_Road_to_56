#!/usr/bin/env python3
#20261206_kpopmodder: Keep the four selected narrative files reproducible above unchanged gameplay and historical source contracts.
"""Check the bounded December 6 prose successor and its four provenance rows."""

from __future__ import annotations

import argparse
import base64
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
LOCK_NAME = 'tools/hok_prose_refresh_lock.json'
CAPSULE = 'docs/upstream/hok-prose-update-20261206'
PATHS = frozenset(f'localisation/{lang}/{stem}_l_{lang}.yml'
                  for lang in ('english', 'korean')
                  for stem in ('korea_focus', 'HOK_KOR_royal_followup'))
ROW = re.compile(r'(?m)^\s*([A-Za-z0-9_.-]+):(\d*)[ \t]+"((?:[^"\\\r\n]|\\[^\r\n])*)"[ \t]*(?:#[^\r\n]*)?\r?$')
TOKENS = re.compile(r'\$[^$\r\n]+\$|\[[^\]\r\n]+\]|£[A-Za-z0-9_]+|@[A-Z][A-Z0-9]{2}')


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def name_of(relative: str | Path) -> str:
    path = Path(str(relative).replace('\\', '/'))
    if path.is_absolute():
        path = path.resolve().relative_to(ROOT.resolve())
    if '..' in path.parts:
        raise ValueError('Narrative prose path escapes the repository')
    name = path.as_posix()
    return next((known for known in PATHS if known.casefold() == name.casefold()), name)


def checked_path(base: Path, relative: str) -> Path:
    part = Path(relative)
    path = base / part
    if part.is_absolute() or '..' in part.parts or not path.resolve().is_relative_to(base.resolve()):
        raise ValueError('Narrative prose path escapes its declared root')
    for item in (path, *path.parents):
        if item == base.parent:
            break
        if item.is_symlink() or getattr(item, 'is_junction', lambda: False)():
            raise ValueError('Linked narrative prose path is not allowed: ' + relative)
    return path


@lru_cache(maxsize=1)
def lock() -> dict:
    config = json.loads(checked_path(ROOT, LOCK_NAME).read_text(encoding='utf-8'))
    if (config.get('format') != 1 or config.get('revision') != '2026-12-06-narrative-prose-v1'
            or config.get('snapshot') != CAPSULE or set(config.get('outputs', {})) != PATHS
            or config.get('donor_source', {}).get('head') != '4399eb29f71babcb74b777f79db587d1e229d892'
            or config.get('translation_source', {}).get('head') != '7631e8fd8e8a2c4d8dd62c97f51e525e661d4e2f'
            or config.get('rt56_manifest') != '5733458096425594575'):
        raise ValueError('Unreviewed narrative prose source or output inventory')
    return config


def frozen(record: dict) -> bytes:
    payload = checked_path(ROOT / CAPSULE, record['snapshot']).read_bytes()
    if len(payload) != record['size'] or sha(payload) != record['sha256']:
        raise ValueError('Narrative prose snapshot drift: ' + record['snapshot'])
    return payload


def entries(payload: bytes) -> dict[str, tuple[str, str]]:
    rows = [(r[1], (r[2], r[3])) for r in ROW.finditer(payload.decode('utf-8-sig'))]
    if len(rows) != len(dict(rows)):
        raise ValueError('Duplicate keys in selected narrative prose file')
    return dict(rows)


@lru_cache(maxsize=1)
def build_outputs() -> dict[str, bytes]:
    config = lock()
    manifest = json.loads(frozen(config['source_manifest']).decode('utf-8'))
    for key in ('donor_source', 'translation_source', 'preserved_locks'):
        if manifest[key] != config[key]:
            raise ValueError('Narrative prose source metadata disagreement: ' + key)
    declared_inputs = {record['snapshot']: record for group in ('donor_files', 'translation_files')
                       for record in manifest[group].values()}
    if config['inputs'] != declared_inputs or config['ledger_before'] != manifest['ledger_before']:
        raise ValueError('Narrative prose source input or ledger inventory disagreement')
    for name, digest in config['preserved_locks'].items():
        if sha(checked_path(ROOT, name).read_bytes()) != digest:
            raise ValueError('Historical narrative prose source lock changed: ' + name)
    for record in config['inputs'].values():
        frozen(record)
    outputs = {}
    for name, record in config['outputs'].items():
        if (record['before'] != manifest['compat_before'][name]
                or record['wording_source'] != ('translation/' if '/english/' in name else 'donor/') + name):
            raise ValueError('Narrative prose declared predecessor or wording source drift: ' + name)
        before = previous_bytes(name)
        cursor, chunks = 0, []
        for edit in record['edits']:
            start, end = edit['start'], edit['end']
            expected = base64.b64decode(edit['before'], validate=True)
            replacement = base64.b64decode(edit['after'], validate=True)
            if (type(start) is not int or type(end) is not int
                    or not cursor <= start <= end <= len(before) or before[start:end] != expected):
                raise ValueError('Narrative prose bounded predecessor drift: ' + name)
            chunks.extend((before[cursor:start], replacement))
            cursor = end
        output = b''.join((*chunks, before[cursor:]))
        language = 'english' if '/english/' in name else 'korean'
        if (sha(output) != record['sha256'] or len(output) != record['size']
                or not output.startswith(f'\ufeffl_{language}:'.encode('utf-8'))):
            raise ValueError('Narrative prose output hash, size or encoding drift: ' + name)
        old, new = entries(before), entries(output)
        if list(old) != list(new) or any(old[key][0] != new[key][0] for key in old):
            raise ValueError('Narrative prose key/order/version changed: ' + name)
        changed = {key for key in old if old[key] != new[key]}
        if changed != set(record['changed_keys']) or len(record['changed_keys']) != len(changed):
            raise ValueError('Narrative prose changed-key inventory drift: ' + name)
        source = entries(frozen(config['inputs'][record['wording_source']]))
        for key in changed:
            if (new[key] != source[key]
                    or Counter(TOKENS.findall(old[key][1])) != Counter(TOKENS.findall(new[key][1]))):
                raise ValueError('Narrative prose selected meaning or protected tokens changed: ' + key)
        if language == 'english' and re.search('[\uac00-\ud7a3]', output.decode('utf-8-sig')):
            raise ValueError('Korean text in selected English narrative prose file: ' + name)
        outputs[name] = output
    return outputs


def previous_bytes(relative: str | Path) -> bytes:
    return frozen(lock()['outputs'][name_of(relative)]['before'])


def historical_bytes(relative: str | Path, data: bytes) -> bytes:
    #20261206_kpopmodder: Reverse only the exact later one-key English review before preserving the selected narrative source.
    from english_prose_review import historical_bytes as review_historical
    data = review_historical(relative, data)
    name = name_of(relative)
    if name in PATHS and sha(data) == lock()['outputs'][name]['sha256']:
        if data != build_outputs()[name]:
            raise ValueError('Narrative prose final-output proof failed: ' + name)
        return previous_bytes(name)
    return data


def finalize_one(relative: str | Path, data: bytes) -> bytes:
    from english_prose_review import finalize_one as review_finalize, historical_bytes as review_historical
    data = review_historical(relative, data)
    name = name_of(relative)
    if name not in PATHS:
        return review_finalize(relative, data)
    expected = build_outputs()[name]
    if data not in (previous_bytes(name), expected):
        raise ValueError('Unreviewed narrative prose predecessor: ' + name)
    return review_finalize(relative, expected)


def verify_runtime() -> None:
    from english_prose_review import finalize_one as review_finalize
    for name, expected in build_outputs().items():
        if checked_path(ROOT, name).read_bytes() != review_finalize(name, expected):
            raise ValueError('Narrative prose runtime is stale: ' + name)


def original_expected_ledger() -> bytes:
    baseline = frozen(lock()['ledger_before'])
    reader = csv.DictReader(io.StringIO(baseline.decode('utf-8'), newline=''))
    fields = reader.fieldnames
    if fields is None:
        raise ValueError('Narrative prose provenance schema is absent')
    lines, start, seen = baseline.splitlines(keepends=True), reader.line_num, set()
    chunks = [b''.join(lines[:start])]
    for row in reader:
        raw, start = b''.join(lines[start:reader.line_num]), reader.line_num
        name = row['output_path']
        if name not in PATHS:
            chunks.append(raw)
            continue
        record = lock()['outputs'][name]
        if (name in seen or row['output_sha256'].lower() != record['before']['sha256']
                or row['integration_class'] != record['classification']):
            raise ValueError('Narrative prose ledger predecessor drift: ' + name)
        seen.add(name)
        row['output_sha256'] = sha(build_outputs()[name])
        row['reason'] += ('; 2026-12-06 selected ideological and royal narrative prose: '
                          + LOCK_NAME + '; stable keys, RT56 references and earlier authorship retained')
        stream = io.StringIO(newline='')
        csv.DictWriter(stream, fieldnames=fields, lineterminator='\n').writerow(row)
        chunks.append(stream.getvalue().encode('utf-8'))
    if seen != PATHS:
        raise ValueError('Narrative prose ledger is missing selected rows')
    return b''.join(chunks)


def expected_ledger() -> bytes:
    from english_prose_review import ledger_bytes as review_ledger
    return review_ledger(original_expected_ledger())


def historical_ledger_bytes(data: bytes) -> bytes:
    from english_prose_review import historical_ledger_bytes as review_historical_ledger
    data = review_historical_ledger(data)
    return frozen(lock()['ledger_before']) if data == original_expected_ledger() else data


def ledger_bytes(data: bytes) -> bytes:
    from english_prose_review import historical_ledger_bytes as review_historical_ledger, ledger_bytes as review_ledger
    data = review_historical_ledger(data)
    expected = original_expected_ledger()
    if data not in (frozen(lock()['ledger_before']), expected):
        raise ValueError('Narrative prose ledger refuses unrelated row changes')
    return review_ledger(expected)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--check', action='store_true')
    mode.add_argument('--ledger-check', action='store_true')
    mode.add_argument('--ledger-apply', action='store_true')
    args = parser.parse_args()
    try:
        verify_runtime()
        if args.ledger_check or args.ledger_apply:
            path = checked_path(ROOT, lock()['ledger_path'])
            expected = ledger_bytes(path.read_bytes())
            if args.ledger_apply:
                if path.read_bytes() != expected:
                    path.write_bytes(expected)
            elif path.read_bytes() != expected:
                raise ValueError('Narrative prose ledger is stale')
        print('PASS narrative prose: four exact outputs and their selected source wording; gameplay and historical locks retained')
        return 0
    except (OSError, ValueError, KeyError, TypeError) as error:
        print('ERROR: ' + str(error), file=sys.stderr)
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
