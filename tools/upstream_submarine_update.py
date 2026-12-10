#!/usr/bin/env python3
#20261209_kpopmodder: Preserve the selected hundred-submarine successor without changing historical source pins.
"""Exact three-file Korean submarine successor; no game or launcher mutation."""

from __future__ import annotations

import argparse
import csv
from functools import lru_cache
import hashlib
import io
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
LOCK_NAME = 'tools/hok_submarine_update_lock.json'
CAPSULE = 'docs/upstream/hok-submarines-100-20261209'
EFFECT = 'common/scripted_effects/HOK_KOR_starting_submarines_effects.txt'
OOBS = tuple('history/units/HOK_KOR_starting_submarines_' + stem + '.txt' for stem in ('mtg', 'legacy'))
PATHS = frozenset((EFFECT, *OOBS))
LEDGER = 'docs/audits/2026-09-06-production-file-classification.csv'
SHIP = re.compile(rb'^\s*ship = (.+)$', re.M)


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def checked_path(base: Path, relative: str) -> Path:
    part = Path(relative)
    path = base / part
    if part.is_absolute() or '..' in part.parts or not path.resolve().is_relative_to(base.resolve()):
        raise ValueError('Submarine successor path escapes its root')
    for item in (path, *path.parents):
        if item == base.parent:
            break
        if item.is_symlink() or getattr(item, 'is_junction', lambda: False)():
            raise ValueError('Linked submarine successor path is not allowed')
    return path


def name_of(relative: str | Path) -> str:
    path = Path(str(relative).replace('\\', '/'))
    if path.is_absolute():
        path = path.relative_to(ROOT)
    checked_path(ROOT, path.as_posix())
    name = path.as_posix()
    return next((item for item in PATHS if item.casefold() == name.casefold()), name)


@lru_cache(maxsize=1)
def lock() -> dict:
    config = json.loads(checked_path(ROOT, LOCK_NAME).read_text(encoding='utf-8'))
    if (config.get('format') != 1 or config.get('revision') != '2026-12-09-submarines-100-v1'
            or config.get('snapshot') != CAPSULE or set(config.get('outputs', {})) != PATHS
            or config.get('source_commit') != 'c196e2478f3b87a9fba388e1de237ad531fbf468'
            or config.get('source_kind') != 'reviewed-working-tree-snapshot'
            or config.get('ledger_path') != LEDGER
            or config.get('authorised_scope') != 'one-hundred-reinforcements-five-twenty-boat-task-forces'):
        raise ValueError('Unreviewed submarine successor source or scope')
    return config


def frozen(record: dict) -> bytes:
    base = checked_path(ROOT, CAPSULE)
    data = checked_path(base, record['snapshot']).read_bytes()
    if sha(data) != record['sha256'] or len(data) != record['size']:
        raise ValueError('Submarine successor snapshot drift: ' + record['snapshot'])
    return data


@lru_cache(maxsize=1)
def build_outputs() -> dict[str, bytes]:
    config = lock()
    for relative, digest in config['preserved_locks'].items():
        if sha(checked_path(ROOT, relative).read_bytes()) != digest:
            raise ValueError('Historical source lock changed: ' + relative)
    manifest = json.loads(frozen(config['source_manifest']).decode('utf-8'))
    if (manifest['source_commit'] != config['source_commit']
            or manifest['source_root'] != config['source_root']
            or manifest['rt56_manifest'] != config['rt56_manifest']
            or manifest['preserved_locks'] != config['preserved_locks']
            or set(manifest['selected_donor_files']) != PATHS | {'docs/incidents/2026-12-04-korean-submarine-reinforcements.md'}):
        raise ValueError('Submarine successor source manifest metadata drift')
    document = frozen(config['donor_document'])
    document_record = manifest['selected_donor_files']['docs/incidents/2026-12-04-korean-submarine-reinforcements.md']
    if document_record != {'sha256': sha(document), 'size': len(document)}:
        raise ValueError('Submarine successor document manifest drift')
    result = {}
    for name, record in config['outputs'].items():
        before, donor = frozen(record['before']), frozen(record['donor'])
        if manifest['selected_donor_files'][name] != {'sha256': sha(donor), 'size': len(donor)}:
            raise ValueError('Submarine successor selected source manifest drift: ' + name)
        # Retain this port's dated attribution line; the rest is the selected HOK source.
        prefix = before.splitlines(keepends=True)[0]
        if not prefix.startswith(b'#20261205_kpopmodder: Port the '):
            raise ValueError('Submarine port predecessor attribution changed: ' + name)
        data = prefix + donor
        if sha(data) != record['sha256'] or len(data) != record['size']:
            raise ValueError('Submarine successor final byte contract changed: ' + name)
        result[name] = data
    verify_semantics(result)
    return result


def verify_semantics(outputs: dict[str, bytes]) -> None:
    config = lock()
    def code(data: bytes) -> list[bytes]:
        return [line for line in data.splitlines() if not line.lstrip().startswith(b'#')]
    if code(outputs[EFFECT]) != code(frozen(config['outputs'][EFFECT]['before'])):
        raise ValueError('Submarine successor changed delivery, technology or equipment effects')
    for name in OOBS:
        data, before = outputs[name], frozen(config['outputs'][name]['before'])
        ships, original = SHIP.findall(data), SHIP.findall(before)
        if len(ships) != 100 or len(original) != 50 or ships[:50] != original:
            raise ValueError('Submarine successor changed the original fifty boats: ' + name)
        forces = data.split(b'task_force = {')[1:]
        if len(forces) != 5 or [len(SHIP.findall(force)) for force in forces] != [20] * 5:
            raise ValueError('Submarine successor five-by-twenty allocation drift: ' + name)
        names = re.findall(rb'^\s*ship = \{ name = "([^"]+)"', data, re.M)
        if len(names) != 100 or len(set(names)) != 100:
            raise ValueError('Submarine successor duplicate or missing ship names: ' + name)
        signature = lambda row: re.sub(rb'name = "[^"]+"', b'name = ""', row, count=1)
        if any(signature(row) != signature(original[0]) for row in ships):
            raise ValueError('Submarine successor changed ship equipment or performance: ' + name)
        if (re.findall(rb'naval_base = (\d+)', data) != [b'848']
                or re.findall(rb'location = (\d+)', data) != [b'848'] * 5
                or re.findall(rb'^\s*name = "Je (\d+) Jamsu-Jeondae"', data, re.M)
                != [b'5', b'6', b'7', b'8', b'9']):
            raise ValueError('Submarine successor fleet or port reference drift: ' + name)


def historical_bytes(relative: str | Path, data: bytes) -> bytes:
    #20261209_kpopmodder: Remove only the exact later bilingual narrative before preserving submarine ancestry.
    from upstream_submarine_lore import historical_bytes as lore_historical
    data = lore_historical(relative, data)
    name = name_of(relative)
    if name in PATHS and sha(data) == lock()['outputs'][name]['sha256']:
        if data != build_outputs()[name]:
            raise ValueError('Submarine successor final proof failed: ' + name)
        return frozen(lock()['outputs'][name]['before'])
    return data


def finalize_one(relative: str | Path, data: bytes) -> bytes:
    from upstream_submarine_lore import finalize_one as lore_finalize, historical_bytes as lore_historical
    name = name_of(relative)
    if name not in PATHS:
        return lore_finalize(relative, data)
    data = lore_historical(relative, data)
    expected = build_outputs()[name]
    if data not in (frozen(lock()['outputs'][name]['before']), expected):
        raise ValueError('Unreviewed submarine successor predecessor: ' + name)
    return lore_finalize(relative, expected)


@lru_cache(maxsize=1)
def original_expected_ledger() -> bytes:
    config = lock()
    baseline = frozen(config['ledger_before'])
    outputs = build_outputs()
    reader = csv.DictReader(io.StringIO(baseline.decode('utf-8'), newline=''))
    fields = reader.fieldnames
    if fields is None:
        raise ValueError('Submarine successor provenance schema is absent')
    lines, cursor, seen = baseline.splitlines(keepends=True), reader.line_num, set()
    chunks = [b''.join(lines[:cursor])]
    for row in reader:
        raw, cursor = b''.join(lines[cursor:reader.line_num]), reader.line_num
        name = row['output_path']
        if name not in PATHS:
            chunks.append(raw)
            continue
        record = config['outputs'][name]
        if (name in seen or row['integration_class'] != 'ADD'
                or row['output_sha256'].lower() != record['before']['sha256']):
            raise ValueError('Submarine successor provenance predecessor changed: ' + name)
        seen.add(name)
        row['output_sha256'] = sha(outputs[name]).upper()
        row['reason'] += ('; 2026-12-09 hundred-submarine reinforcement successor: '
                          + LOCK_NAME + '; source=' + config['source_commit']
                          + '+working-tree; original HOK authorship and previous source pins retained'
                          + '; source_snapshot=' + CAPSULE + '/' + record['donor']['snapshot'])
        stream = io.StringIO(newline='')
        csv.DictWriter(stream, fieldnames=fields, lineterminator='\n').writerow(row)
        chunks.append(stream.getvalue().encode('utf-8'))
    if seen != PATHS:
        raise ValueError('Submarine successor provenance rows are missing')
    return b''.join(chunks)


def historical_ledger_bytes(data: bytes) -> bytes:
    from upstream_submarine_lore import historical_ledger_bytes as lore_historical_ledger
    data = lore_historical_ledger(data)
    return frozen(lock()['ledger_before']) if data == original_expected_ledger() else data


def expected_ledger() -> bytes:
    from upstream_submarine_lore import ledger_bytes as lore_ledger
    return lore_ledger(original_expected_ledger())


def ledger_bytes(data: bytes) -> bytes:
    #20261209_kpopmodder: Keep the later narrative's two provenance rows through earlier public chains.
    from upstream_submarine_lore import historical_ledger_bytes as lore_historical_ledger, ledger_bytes as lore_ledger
    data = lore_historical_ledger(data)
    expected = original_expected_ledger()
    if data not in (frozen(lock()['ledger_before']), expected):
        raise ValueError('Submarine successor refuses unrelated provenance changes')
    return lore_ledger(expected)


def preflight() -> list[tuple[Path, bytes]]:
    #20261210_kpopmodder: Earlier writers must preserve the exact later history registration.
    from upstream_submarine_lore import finalize_one as lore_finalize, historical_bytes as lore_historical
    pending = []
    for name, expected in build_outputs().items():
        path = checked_path(ROOT, name)
        current = path.read_bytes()
        if lore_historical(name, current) not in (frozen(lock()['outputs'][name]['before']), expected):
            raise ValueError('Independently changed submarine runtime: ' + name)
        expected = lore_finalize(name, expected)
        if current != expected:
            pending.append((path, expected))
    return pending


def verify_runtime() -> None:
    from upstream_submarine_lore import historical_bytes as lore_historical
    for name, expected in build_outputs().items():
        if lore_historical(name, checked_path(ROOT, name).read_bytes()) != expected:
            raise ValueError('Submarine successor runtime is stale: ' + name)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--check', action='store_true')
    mode.add_argument('--apply', action='store_true', help='Preflight all three files before writing only the selected runtime successors')
    mode.add_argument('--ledger-check', action='store_true')
    mode.add_argument('--ledger-apply', action='store_true')
    args = parser.parse_args()
    try:
        if args.apply:
            pending = preflight()
            for path, data in pending:
                path.write_bytes(data)
            print(f'PASS submarine successor: {len(pending)} of three bounded runtime files written')
        verify_runtime()
        if args.ledger_check or args.ledger_apply:
            path = checked_path(ROOT, LEDGER)
            current = path.read_bytes()
            expected = ledger_bytes(current)
            if args.ledger_apply and current != expected:
                path.write_bytes(expected)
            elif not args.ledger_apply and current != expected:
                raise ValueError('Submarine successor provenance is stale')
        print('PASS Korean submarine successor: MTG and legacy 100 boats, five twenty-boat task forces; original fifty and delivery retained')
        print('RUNTIME NOT PROVEN: actual load, UI, six startup/DLC branches, old saves and multiplayer.')
        return 0
    except (OSError, ValueError, KeyError, TypeError) as error:
        print('ERROR: ' + str(error), file=sys.stderr)
        return 1


if __name__ == '__main__':
    raise SystemExit(main())

