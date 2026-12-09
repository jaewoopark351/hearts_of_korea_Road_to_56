#!/usr/bin/env python3
#20261206_kpopmodder: Remove only the explicitly authorised RT56 target-state suffix from 24 English descriptions.
"""Exact text-only successor; Korean, geographic conditions and older pins stay intact."""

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
LOCK_NAME = 'tools/hok_english_manchurian_alignment_lock.json'
CAPSULE = 'docs/upstream/hok-english-manchurian-alignment-20261206'
OUTPUT = 'localisation/english/HOK_KOR_manchurian_followup_l_english.yml'
ROW = re.compile(r'(?m)^([ \t]*([A-Za-z0-9_.-]+):(\d*)[ \t]+")((?:[^"\\\r\n]|\\[^\r\n])*)("[ \t]*(?:#[^\r\n]*)?\r?$)')
TOKENS = re.compile(r'\$[^$\r\n]+\$|\[[^\]\r\n]+\]|§.|£[A-Za-z0-9_]+|@[A-Z][A-Z0-9]{2}|\\[nrt"\\]')
SUFFIX = re.compile(r' Target states: \$STATE_\d+\$(?:, \$STATE_\d+\$)*\. All target states must be owned and fully controlled\.')


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def name_of(relative: str | Path) -> str:
    path = Path(str(relative).replace('\\', '/'))
    if path.is_absolute():
        path = path.resolve().relative_to(ROOT.resolve())
    if '..' in path.parts:
        raise ValueError('Manchurian English alignment path escapes the repository')
    name = path.as_posix()
    return OUTPUT if name.casefold() == OUTPUT.casefold() else name


def checked_path(base: Path, relative: str) -> Path:
    part = Path(relative)
    path = base / part
    if part.is_absolute() or '..' in part.parts or not path.resolve().is_relative_to(base.resolve()):
        raise ValueError('Manchurian English alignment path escapes its root')
    for item in (path, *path.parents):
        if item == base.parent:
            break
        if item.is_symlink() or getattr(item, 'is_junction', lambda: False)():
            raise ValueError('Linked Manchurian English alignment path is not allowed')
    return path


@lru_cache(maxsize=1)
def lock() -> dict:
    config = json.loads(checked_path(ROOT, LOCK_NAME).read_text(encoding='utf-8'))
    if (config.get('format') != 1 or config.get('revision') != '2026-12-06-manchurian-english-alignment-v1'
            or config.get('snapshot') != CAPSULE or config.get('output') != OUTPUT
            or config.get('authorised_scope') != 'remove-rt56-target-state-guidance-only'
            or len(config.get('edits', {})) != 24 or len(config.get('parts', {})) != 2
            or any(re.fullmatch(r'HOK_KOR_mc_\w+_desc', key) is None for key in config['edits'])):
        raise ValueError('Unreviewed Manchurian English alignment scope')
    return config


def frozen(record: dict) -> bytes:
    data = checked_path(ROOT / CAPSULE, record['snapshot']).read_bytes()
    if sha(data) != record['sha256'] or len(data) != record['size']:
        raise ValueError('Manchurian English alignment snapshot drift: ' + record['snapshot'])
    return data


def entries(data: bytes) -> dict:
    rows = [(r[2], (r[3], r[4])) for r in ROW.finditer(data.decode('utf-8-sig'))]
    if len(rows) != len(dict(rows)):
        raise ValueError('Manchurian English alignment duplicate keys')
    return dict(rows)


def rewrite(data: bytes, keys) -> bytes:
    edits, seen = lock()['edits'], set()
    def replace(row: re.Match) -> str:
        if row[2] not in keys:
            return row[0]
        edit = edits[row[2]]
        if row[2] in seen or (row[3], row[4]) != (edit['version'], edit['before']):
            raise ValueError('Manchurian English alignment predecessor changed: ' + row[2])
        seen.add(row[2])
        return row[1] + edit['after'] + row[5]
    bom = data.startswith(b'\xef\xbb\xbf')
    result = ROW.sub(replace, data.decode('utf-8-sig')).encode('utf-8-sig' if bom else 'utf-8')
    if seen != set(keys):
        raise ValueError('Manchurian English alignment changed-key inventory drift')
    return result


@lru_cache(maxsize=1)
def build_output() -> bytes:
    config = lock()
    for relative, digest in config['preserved_locks'].items():
        if sha(checked_path(ROOT, relative).read_bytes()) != digest:
            raise ValueError('Historical Manchurian English alignment lock changed: ' + relative)
    source = entries(frozen(config['english_source']))
    frozen(config['korean_source'])
    for key, edit in config['edits'].items():
        suffix = edit['suffix']
        if (SUFFIX.fullmatch(suffix) is None or edit['before'] != edit['after'] + suffix
                or source[key] != (edit['version'], edit['after'])):
            raise ValueError('Manchurian English alignment changes more than the authorised suffix: ' + key)
        removed = Counter(TOKENS.findall(suffix))
        if (any(re.fullmatch(r'\$STATE_\d+\$', token) is None for token in removed)
                or Counter(TOKENS.findall(edit['before'])) != Counter(TOKENS.findall(edit['after'])) + removed):
            raise ValueError('Manchurian English alignment changes unapproved technical tokens: ' + key)
    output = rewrite(frozen(config['before']), config['edits'])
    if sha(output) != config['after_sha256'] or len(output) != config['after_size']:
        raise ValueError('Manchurian English alignment final byte contract changed')
    return output


def historical_bytes(relative: str | Path, data: bytes) -> bytes:
    #20261209_kpopmodder: Reverse only the exact submarine successor before checking the unchanged English ancestor.
    from upstream_submarine_update import historical_bytes as submarine_historical
    data = submarine_historical(relative, data)
    if name_of(relative) == OUTPUT and sha(data) == lock()['after_sha256']:
        if data != build_output():
            raise ValueError('Manchurian English alignment final proof failed')
        return frozen(lock()['before'])
    return data


def finalize_one(relative: str | Path, data: bytes) -> bytes:
    from upstream_submarine_update import finalize_one as submarine_finalize
    if name_of(relative) != OUTPUT:
        return submarine_finalize(relative, data)
    expected = build_output()
    if data not in (frozen(lock()['before']), expected):
        raise ValueError('Unreviewed Manchurian English alignment predecessor')
    return submarine_finalize(relative, expected)


def original_expected_ledger() -> bytes:
    config = lock()
    baseline = frozen(config['ledger_before'])
    reader = csv.DictReader(io.StringIO(baseline.decode('utf-8'), newline=''))
    fields = reader.fieldnames
    if fields is None:
        raise ValueError('Manchurian English alignment ledger schema is absent')
    lines, cursor, seen = baseline.splitlines(keepends=True), reader.line_num, 0
    chunks = [b''.join(lines[:cursor])]
    for row in reader:
        raw, cursor = b''.join(lines[cursor:reader.line_num]), reader.line_num
        if row['output_path'] != OUTPUT:
            chunks.append(raw)
            continue
        if row['output_sha256'].lower() != config['before']['sha256'] or seen:
            raise ValueError('Manchurian English alignment provenance predecessor changed')
        seen += 1
        row['output_sha256'] = config['after_sha256']
        row['reason'] += '; 2026-12-06 explicitly authorised removal of 24 English target-state suffixes: ' + LOCK_NAME + '; Korean and actual regional conditions retained'
        stream = io.StringIO(newline='')
        csv.DictWriter(stream, fieldnames=fields, lineterminator='\n').writerow(row)
        chunks.append(stream.getvalue().encode('utf-8'))
    if seen != 1:
        raise ValueError('Manchurian English alignment ledger output is missing')
    return b''.join(chunks)


def historical_ledger_bytes(data: bytes) -> bytes:
    from upstream_submarine_update import historical_ledger_bytes as submarine_historical_ledger
    data = submarine_historical_ledger(data)
    return frozen(lock()['ledger_before']) if data == original_expected_ledger() else data


def expected_ledger() -> bytes:
    from upstream_submarine_update import ledger_bytes as submarine_ledger
    return submarine_ledger(original_expected_ledger())


def ledger_bytes(data: bytes) -> bytes:
    #20261209_kpopmodder: Preserve the three submarine provenance rows through every earlier public ledger chain.
    from upstream_submarine_update import historical_ledger_bytes as submarine_historical_ledger, ledger_bytes as submarine_ledger
    data = submarine_historical_ledger(data)
    expected = original_expected_ledger()
    if data not in (frozen(lock()['ledger_before']), expected):
        raise ValueError('Manchurian English alignment refuses unrelated provenance changes')
    return submarine_ledger(expected)


def verify_runtime() -> None:
    config = lock()
    if checked_path(ROOT, OUTPUT).read_bytes() != build_output():
        raise ValueError('Manchurian English alignment runtime is stale')
    for relative, record in config['parts'].items():
        if checked_path(ROOT, relative).read_bytes() != rewrite(frozen(record['before']), record['keys']):
            raise ValueError('Manchurian English alignment source fragment is stale: ' + relative)
    if checked_path(ROOT, config['korean_path']).read_bytes() != frozen(config['korean_source']):
        raise ValueError('Manchurian English alignment changed its Korean source')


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
            current = path.read_bytes()
            expected = ledger_bytes(current)
            if args.ledger_apply and current != expected:
                path.write_bytes(expected)
            elif not args.ledger_apply and current != expected:
                raise ValueError('Manchurian English alignment ledger is stale')
        print('PASS Manchurian English alignment: 24 authorised suffix removals, one output and provenance row; Korean and gameplay retained')
        return 0
    except (OSError, ValueError, KeyError, TypeError) as error:
        print('ERROR: ' + str(error), file=sys.stderr)
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
