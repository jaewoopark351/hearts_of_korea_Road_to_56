#!/usr/bin/env python3
#20261206_kpopmodder: Preserve Yamato as a country metonym in one reviewed English focus description.
"""Exact one-key review successor above the immutable selected narrative source."""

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
LOCK_NAME = 'tools/hok_english_prose_review_lock.json'
CAPSULE = 'docs/upstream/hok-english-prose-review-20261206'
OUTPUT = 'localisation/english/korea_focus_l_english.yml'
PART = 'src/runtime/presentation/localisation/english/korea_focus_l_english/neutral_diplomacy/010.part'
KEY = 'KOR_revenge_yimjin_desc'
ROW = re.compile(r'(?m)^([ \t]*([A-Za-z0-9_.-]+):(\d*)[ \t]+")((?:[^"\\\r\n]|\\[^\r\n])*)("[ \t]*(?:#[^\r\n]*)?\r?$)')
TOKENS = re.compile(r'\$[^$\r\n]+\$|\[[^\]\r\n]+\]|§.|£[A-Za-z0-9_]+|@[A-Z][A-Z0-9]{2}|\\[nrt"\\]')


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def name_of(relative: str | Path) -> str:
    path = Path(str(relative).replace('\\', '/'))
    if path.is_absolute():
        path = path.resolve().relative_to(ROOT.resolve())
    if '..' in path.parts:
        raise ValueError('English prose review path escapes the repository')
    name = path.as_posix()
    return OUTPUT if name.casefold() == OUTPUT.casefold() else name


#20261206_kpopmodder: Apply the same containment and link checks to the scoped ledger as to frozen source paths.
def output_path(relative: str) -> Path:
    part = Path(relative)
    path = ROOT / part
    if part.is_absolute() or '..' in part.parts or not path.resolve().is_relative_to(ROOT.resolve()):
        raise ValueError('English prose review output escapes the repository')
    for item in (path, *path.parents):
        if item == ROOT.parent:
            break
        if item.is_symlink() or getattr(item, 'is_junction', lambda: False)():
            raise ValueError('Linked English prose review output is not allowed')
    return path


@lru_cache(maxsize=1)
def lock() -> dict:
    record = json.loads((ROOT / LOCK_NAME).read_text(encoding='utf-8'))
    if (record.get('format') != 1 or record.get('revision') != '2026-12-06-yamato-metonym-v1'
            or record.get('output') != OUTPUT or record.get('part') != PART or record.get('key') != KEY
            or record.get('snapshot') != CAPSULE
            or record.get('before_value', '').count('so that the Yamato people can never again') != 1
            or record.get('after_value') != record['before_value'].replace(
                'so that the Yamato people can never again', 'so that Yamato can never again')):
        raise ValueError('Unreviewed English prose review inventory or meaning')
    return record


def frozen(record: dict) -> bytes:
    base = ROOT / CAPSULE
    relative = Path(record['snapshot'])
    path = base / relative
    if relative.is_absolute() or '..' in relative.parts or not path.resolve().is_relative_to(base.resolve()):
        raise ValueError('English prose review snapshot escapes its capsule')
    for item in (path, *path.parents):
        if item == base.parent:
            break
        if item.is_symlink() or getattr(item, 'is_junction', lambda: False)():
            raise ValueError('Linked English prose review source is not allowed')
    data = path.read_bytes()
    if sha(data) != record['sha256'] or len(data) != record['size']:
        raise ValueError('English prose review snapshot drift: ' + record['snapshot'])
    return data


def replace_value(data: bytes) -> bytes:
    config, seen = lock(), []
    def replace(row: re.Match) -> str:
        if row[2] != KEY:
            return row[0]
        if row[3] != config['version'] or row[4] != config['before_value']:
            raise ValueError('English prose review predecessor wording/version changed')
        seen.append(KEY)
        return row[1] + config['after_value'] + row[5]
    bom = data.startswith(b'\xef\xbb\xbf')
    output = ROW.sub(replace, data.decode('utf-8-sig')).encode('utf-8-sig' if bom else 'utf-8')
    if seen != [KEY]:
        raise ValueError('English prose review key is missing or duplicated')
    return output


@lru_cache(maxsize=1)
def build_output() -> bytes:
    config = lock()
    if sha((ROOT / config['preceding_lock']).read_bytes()) != config['preceding_lock_sha256']:
        raise ValueError('Selected narrative source lock changed during English review')
    if Counter(TOKENS.findall(config['before_value'])) != Counter(TOKENS.findall(config['after_value'])):
        raise ValueError('English prose review changed protected tokens')
    frozen(config['korean_source'])
    source_rows = {r[2]: (r[3], r[4]) for r in ROW.finditer(frozen(config['english_source']).decode('utf-8-sig'))}
    if source_rows[KEY] != (config['version'], config['after_value']):
        raise ValueError('English prose review differs from the separately selected corrected source')
    output = replace_value(frozen(config['before']))
    if sha(output) != config['after_sha256'] or len(output) != config['after_size']:
        raise ValueError('English prose review final byte contract changed')
    return output


def historical_bytes(relative: str | Path, data: bytes) -> bytes:
    #20261206_kpopmodder: Reverse only the later authorised Manchurian text successor before retaining this one-key review.
    from english_manchurian_alignment import historical_bytes as manchurian_historical
    data = manchurian_historical(relative, data)
    if name_of(relative) == OUTPUT and sha(data) == lock()['after_sha256']:
        if data != build_output():
            raise ValueError('English prose review final proof failed')
        return frozen(lock()['before'])
    return data


def finalize_one(relative: str | Path, data: bytes) -> bytes:
    from english_manchurian_alignment import finalize_one as manchurian_finalize, historical_bytes as manchurian_historical
    data = manchurian_historical(relative, data)
    if name_of(relative) != OUTPUT:
        return manchurian_finalize(relative, data)
    expected = build_output()
    if data not in (frozen(lock()['before']), expected):
        raise ValueError('Unreviewed English prose review predecessor')
    return expected


def original_expected_ledger() -> bytes:
    config = lock()
    baseline = frozen(config['ledger_before'])
    reader = csv.DictReader(io.StringIO(baseline.decode('utf-8'), newline=''))
    fields = reader.fieldnames
    if fields is None:
        raise ValueError('English prose review ledger schema is absent')
    lines, cursor, seen = baseline.splitlines(keepends=True), reader.line_num, 0
    chunks = [b''.join(lines[:cursor])]
    for row in reader:
        raw, cursor = b''.join(lines[cursor:reader.line_num]), reader.line_num
        if row['output_path'] != OUTPUT:
            chunks.append(raw)
            continue
        if row['output_sha256'].lower() != config['before']['sha256'] or seen:
            raise ValueError('English prose review ledger predecessor changed')
        seen += 1
        row['output_sha256'] = config['after_sha256']
        row['reason'] += '; 2026-12-06 one-key English semantic review: ' + LOCK_NAME + '; Yamato country metonym retained; selected narrative source preserved'
        stream = io.StringIO(newline='')
        csv.DictWriter(stream, fieldnames=fields, lineterminator='\n').writerow(row)
        chunks.append(stream.getvalue().encode('utf-8'))
    if seen != 1:
        raise ValueError('English prose review ledger output row is missing')
    return b''.join(chunks)


def expected_ledger() -> bytes:
    from english_manchurian_alignment import ledger_bytes as manchurian_ledger
    return manchurian_ledger(original_expected_ledger())


def historical_ledger_bytes(data: bytes) -> bytes:
    from english_manchurian_alignment import historical_ledger_bytes as manchurian_historical_ledger
    data = manchurian_historical_ledger(data)
    return frozen(lock()['ledger_before']) if data == original_expected_ledger() else data


def ledger_bytes(data: bytes) -> bytes:
    from english_manchurian_alignment import historical_ledger_bytes as manchurian_historical_ledger, ledger_bytes as manchurian_ledger
    data = manchurian_historical_ledger(data)
    expected = original_expected_ledger()
    if data not in (frozen(lock()['ledger_before']), expected):
        raise ValueError('English prose review refuses unrelated provenance changes')
    return manchurian_ledger(expected)


def verify_runtime() -> None:
    config = lock()
    if (ROOT / OUTPUT).read_bytes() != build_output():
        raise ValueError('English prose review runtime is stale')
    if (ROOT / PART).read_bytes() != replace_value(frozen(config['part_before'])):
        raise ValueError('English prose review editable fragment is stale')
    if (ROOT / config['korean_path']).read_bytes() != frozen(config['korean_source']):
        raise ValueError('English prose review changed its Korean source')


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
            path = output_path(lock()['ledger_path'])
            expected = ledger_bytes(path.read_bytes())
            if args.ledger_apply and path.read_bytes() != expected:
                path.write_bytes(expected)
            elif not args.ledger_apply and path.read_bytes() != expected:
                raise ValueError('English prose review ledger is stale')
        print('PASS English prose semantic review: one exact value and one provenance row; selected source and Korean retained')
        return 0
    except (OSError, ValueError, KeyError, TypeError) as error:
        print('ERROR: ' + str(error), file=sys.stderr)
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
