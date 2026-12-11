#!/usr/bin/env python3
#20261210_kpopmodder: Register reinforcement technologies and designs in country history while retaining earlier source pins.
"""Exact submarine history successor; the common assembler owns the history output."""

from __future__ import annotations

import argparse
import base64
import csv
from functools import lru_cache
import hashlib
import io
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
LOCK_NAME = 'tools/hok_submarine_history_lock.json'
CAPSULE = 'docs/upstream/hok-submarine-history-20261210'
HISTORY = 'history/countries/KOR - Korea.txt'
EFFECT = 'common/scripted_effects/HOK_KOR_starting_submarines_effects.txt'
PARTS = tuple('src/runtime/core/history/countries/KOR - Korea/' + leaf for leaf in (
    '006_technology_and_doctrines.part', '008_starting_resources_and_state.part'))
OUTPUTS = frozenset((HISTORY, EFFECT))
LEDGER = 'docs/audits/2026-09-06-production-file-classification.csv'
DONOR_DOCUMENT = 'docs/incidents/2026-12-04-korean-submarine-reinforcements.md'
PRESERVED = frozenset((
    'history/units/HOK_KOR_starting_submarines_mtg.txt',
    'history/units/HOK_KOR_starting_submarines_legacy.txt',
    'common/on_actions/HOK_KOR_starting_navy_on_actions.txt',
    'common/on_actions/gookppong_on_actions.txt',
))
DONOR_FILES = frozenset((HISTORY, EFFECT, *PARTS, DONOR_DOCUMENT,
    'history/units/HOK_KOR_starting_submarines_mtg.txt',
    'history/units/HOK_KOR_starting_submarines_legacy.txt',
    'common/on_actions/HOK_KOR_starting_navy_on_actions.txt',
    'common/scripted_effects/HOK_refactor_startup_gookppong_on_actions_KOR_02_036_armed_forces.txt'))


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def checked_path(base: Path, relative: str) -> Path:
    part = Path(relative)
    path = base / part
    if part.is_absolute() or '..' in part.parts or not path.resolve().is_relative_to(base.resolve()):
        raise ValueError('Submarine history path escapes its root')
    for item in (path, *path.parents):
        if item == base.parent:
            break
        if item.is_symlink() or getattr(item, 'is_junction', lambda: False)():
            raise ValueError('Linked submarine history path is not allowed')
    return path


def name_of(relative: str | Path) -> str:
    path = Path(str(relative).replace('\\', '/'))
    if path.is_absolute():
        path = path.relative_to(ROOT)
    checked_path(ROOT, path.as_posix())
    name = path.as_posix()
    return next((item for item in OUTPUTS if item.casefold() == name.casefold()), name)


@lru_cache(maxsize=1)
def lock() -> dict:
    config = json.loads(checked_path(ROOT, LOCK_NAME).read_text(encoding='utf-8'))
    if (config.get('format') != 1 or config.get('revision') != '2026-12-10-submarine-history-v1'
            or config.get('snapshot') != CAPSULE or config.get('ledger_path') != LEDGER
            or config.get('source_commit') != '8847671d58b9f40c46fd43b2cdaa6147b306d3a2'
            or config.get('source_kind') != 'reviewed-working-tree-snapshot'
            or set(config.get('outputs', {})) != OUTPUTS
            or set(config.get('parts', {})) != set(PARTS)
            or set(config.get('sources', {})) != DONOR_FILES
            or set(config.get('preserved_runtime', {})) != PRESERVED):
        raise ValueError('Unreviewed submarine history source or inventory')
    return config


def frozen(record: dict) -> bytes:
    data = checked_path(checked_path(ROOT, CAPSULE), record['snapshot']).read_bytes()
    if sha(data) != record['sha256'] or len(data) != record['size']:
        raise ValueError('Submarine history snapshot drift: ' + record['snapshot'])
    return data


def patch_bytes(data: bytes, edits: list[dict]) -> bytes:
    chunks, cursor = [], 0
    for edit in edits:
        start, end = edit['start'], edit['end']
        before = base64.b64decode(edit['before'], validate=True)
        after = base64.b64decode(edit['after'], validate=True)
        if (type(start) is not int or type(end) is not int
                or not cursor <= start <= end <= len(data) or data[start:end] != before):
            raise ValueError('Submarine history bounded patch drift')
        chunks.extend((data[cursor:start], after))
        cursor = end
    return b''.join((*chunks, data[cursor:]))


def build_parts() -> dict[str, bytes]:
    result = {}
    for name, record in lock()['parts'].items():
        data = patch_bytes(frozen(record['before']), record['edits'])
        if sha(data) != record['sha256'] or len(data) != record['size']:
            raise ValueError('Submarine history fragment byte contract changed: ' + name)
        result[name] = data
    return result


@lru_cache(maxsize=1)
def build_outputs() -> dict[str, bytes]:
    config = lock()
    if sha(checked_path(ROOT, 'src/runtime_manifest.json').read_bytes()) != config['runtime_manifest_sha256']:
        raise ValueError('Submarine history assembly manifest changed')
    for name, digest in config['preserved_locks'].items():
        if sha(checked_path(ROOT, name).read_bytes()) != digest:
            raise ValueError('Historical source lock changed: ' + name)
    manifest = json.loads(frozen(config['source_manifest']).decode('utf-8'))
    for field in ('source_commit', 'source_kind', 'source_root', 'rt56_manifest', 'preserved_locks'):
        if manifest[field] != config[field]:
            raise ValueError('Submarine history source manifest metadata drift: ' + field)
    if set(manifest['selected_donor_files']) != DONOR_FILES:
        raise ValueError('Submarine history selected donor inventory changed')
    for name, record in config['sources'].items():
        source = frozen(record)
        if manifest['selected_donor_files'][name] != {'sha256': sha(source), 'size': len(source)}:
            raise ValueError('Submarine history selected source manifest drift: ' + name)
    history = frozen(config['outputs'][HISTORY]['before'])
    for name, data in build_parts().items():
        before = frozen(config['parts'][name]['before'])
        if history.count(before) != 1:
            raise ValueError('Submarine history fragment is not unique in its predecessor: ' + name)
        history = history.replace(before, data, 1)
    effect_before = frozen(config['outputs'][EFFECT]['before'])
    prefix = effect_before.splitlines(keepends=True)[0]
    if not prefix.startswith(b'#20261205_kpopmodder: Port the '):
        raise ValueError('Submarine history port attribution changed')
    outputs = {HISTORY: history, EFFECT: prefix + frozen(config['sources'][EFFECT])}
    for name, data in outputs.items():
        record = config['outputs'][name]
        if sha(data) != record['sha256'] or len(data) != record['size']:
            raise ValueError('Submarine history output byte contract changed: ' + name)
    return outputs


def historical_bytes(relative: str | Path, data: bytes) -> bytes:
    #20261211_kpopmodder: Reverse only the proven artwork successor before checking unchanged history and gameplay ancestors.
    from upstream_continuation_icons import historical_bytes as icon_historical
    data = icon_historical(relative, data)
    name = name_of(relative)
    if name in OUTPUTS and sha(data) == lock()['outputs'][name]['sha256']:
        if data != build_outputs()[name]:
            raise ValueError('Submarine history final-output proof failed: ' + name)
        return frozen(lock()['outputs'][name]['before'])
    return data


def finalize_one(relative: str | Path, data: bytes) -> bytes:
    #20261211_kpopmodder: Retain the reviewed artwork references through every earlier finalizer.
    from upstream_continuation_icons import finalize_one as icon_finalize
    name = name_of(relative)
    if name not in OUTPUTS:
        return icon_finalize(relative, data)
    expected = build_outputs()[name]
    if data not in (frozen(lock()['outputs'][name]['before']), expected):
        raise ValueError('Unreviewed submarine history predecessor: ' + name)
    return icon_finalize(relative, expected)


@lru_cache(maxsize=1)
def original_expected_ledger() -> bytes:
    config = lock()
    baseline = frozen(config['ledger_before'])
    outputs = build_outputs()
    reader = csv.DictReader(io.StringIO(baseline.decode('utf-8'), newline=''))
    fields = reader.fieldnames
    if not fields:
        raise ValueError('Submarine history provenance schema is absent')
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
            raise ValueError('Submarine history provenance predecessor changed: ' + name)
        seen.add(name)
        row['output_sha256'] = sha(outputs[name]).upper()
        row['reason'] += ('; 2026-12-10 submarine technology/design history registration: '
                          + LOCK_NAME + '; source=' + config['source_commit']
                          + '+working-tree; existing HOK authorship, delivery and historical pins retained')
        stream = io.StringIO(newline='')
        csv.DictWriter(stream, fieldnames=fields, lineterminator='\n').writerow(row)
        chunks.append(stream.getvalue().encode('utf-8'))
    if seen != OUTPUTS:
        raise ValueError('Submarine history provenance rows are missing')
    return b''.join(chunks)


def historical_ledger_bytes(data: bytes) -> bytes:
    #20261211_kpopmodder: Preserve the exact artwork provenance successor through the immutable history ledger contract.
    from upstream_continuation_icons import historical_ledger_bytes as icon_historical_ledger
    data = icon_historical_ledger(data)
    return frozen(lock()['ledger_before']) if data == original_expected_ledger() else data


def expected_ledger() -> bytes:
    from upstream_continuation_icons import ledger_bytes as icon_ledger
    return icon_ledger(original_expected_ledger())


def ledger_bytes(data: bytes) -> bytes:
    #20261211_kpopmodder: Keep only the approved art rows after the unchanged history-registration provenance.
    from upstream_continuation_icons import historical_ledger_bytes as icon_historical_ledger, ledger_bytes as icon_ledger
    data = icon_historical_ledger(data)
    expected = original_expected_ledger()
    if data not in (frozen(lock()['ledger_before']), expected):
        raise ValueError('Submarine history refuses unrelated provenance changes')
    return icon_ledger(expected)


def apply_sources() -> int:
    outputs, parts = build_outputs(), build_parts()
    pending = []
    for name, expected in {**outputs, **parts}.items():
        record = lock()['outputs' if name in OUTPUTS else 'parts'][name]
        path = checked_path(ROOT, name)
        if path.read_bytes() not in (frozen(record['before']), expected):
            raise ValueError('Independently changed submarine history source/output: ' + name)
        if name != HISTORY and path.read_bytes() != expected:
            pending.append((path, expected))
    for path, data in pending:
        path.write_bytes(data)
    return len(pending)


def verify_runtime() -> None:
    for name, expected in {**build_outputs(), **build_parts()}.items():
        if checked_path(ROOT, name).read_bytes() != expected:
            raise ValueError('Submarine history source/output is stale: ' + name)
    for name, digest in lock()['preserved_runtime'].items():
        if sha(checked_path(ROOT, name).read_bytes()) != digest:
            raise ValueError('Submarine history changed preserved ships or callers: ' + name)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--check', action='store_true')
    mode.add_argument('--apply-sources', action='store_true')
    mode.add_argument('--ledger-check', action='store_true')
    mode.add_argument('--ledger-apply', action='store_true')
    args = parser.parse_args()
    try:
        if args.apply_sources:
            print(f'PASS submarine history sources: {apply_sources()} written; assemble history with build_runtime.py --write')
            return 0
        verify_runtime()
        if args.ledger_check or args.ledger_apply:
            path = checked_path(ROOT, LEDGER)
            current, expected = path.read_bytes(), ledger_bytes(path.read_bytes())
            if args.ledger_apply and current != expected:
                path.write_bytes(expected)
            elif current != expected:
                raise ValueError('Submarine history provenance is stale')
        print('PASS submarine history: two fragments, two runtime outputs, preserved hundred boats and delivery callers')
        print('RUNTIME NOT PROVEN: production UI highlight, actual deployment, old saves and multiplayer.')
        return 0
    except (OSError, ValueError, KeyError, TypeError) as error:
        print('ERROR: ' + str(error), file=sys.stderr)
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
