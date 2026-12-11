#!/usr/bin/env python3
#20261211_kpopmodder: Port only the selected continuation artwork while retaining gameplay, prior pins and legacy images.
"""Exact continuation-art successor; editable fragments remain owned by the assembler."""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import csv
from functools import lru_cache
import hashlib
import io
import json
from pathlib import Path
import re
import struct
import sys

ROOT = Path(__file__).resolve().parents[1]
LOCK_NAME = 'tools/hok_continuation_icons_lock.json'
CAPSULE = 'docs/upstream/hok-continuation-icons-20261211'
SOURCE_COMMIT = '7559fbe568bce3cd2f23c95df81087319e2a6c1c'
LEDGER = 'docs/audits/2026-09-06-production-file-classification.csv'
REGISTRY = 'interface/HOK_KOR_ai_icon_rework.gfx'
SOURCE_MANIFEST = 'docs/data/HOK_CONTINUATION_AI_ICON_REWORK_MANIFEST.json'
SHARED_OVERLAY = 'gfx/interface/goals/shine_overlay.dds'
DONOR_OVERLAY = 'gfx/interface/goals/HOK_KOR/shine_overlay.dds'
#20261211_kpopmodder: Preserve selected artwork as exact external source inputs after the authorized storage relocation.
ARTWORK_ROOT = 'C:/hoi/test/hok-rt56-artwork-20261211-01/sources'
ARTWORK_PREFIX = 'src/artwork/HOK_CONTINUATION/ai_icon_rework/'
ARTWORK_INVENTORY_SHA256 = '9a11ff3645dbbc89a0065b6efced1fa5bbc81fdc36142933358b5363f5347425'
RELOCATION_RECORD = 'docs/implementation/2026-12-11-artwork-source-relocation.md'
KINDS = {'focus': 207, 'national_spirit': 116, 'decision': 51, 'decision_category': 11}
DIMENSIONS = {'focus': (100, 88), 'national_spirit': (60, 68),
              'decision': (32, 32), 'decision_category': (51, 40)}
LEXER = re.compile(r'\s+|\#[^\n]*|"(?:\\.|[^"\\])*"|[{}]|[<>=!]+|[^\s{}<>=!"#]+')


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def checked_path(base: Path, relative: str) -> Path:
    part = Path(relative)
    path = base / part
    if part.is_absolute() or '..' in part.parts or not path.resolve().is_relative_to(base.resolve()):
        raise ValueError('Continuation-art path escapes its root')
    for item in (path, *path.parents):
        if item == base.parent:
            break
        if item.is_symlink() or getattr(item, 'is_junction', lambda: False)():
            raise ValueError('Linked continuation-art path is not allowed')
    return path


def name_of(relative: str | Path) -> str:
    path = Path(str(relative).replace('\\', '/'))
    if path.is_absolute():
        path = path.relative_to(ROOT)
    checked_path(ROOT, path.as_posix())
    return path.as_posix()


@lru_cache(maxsize=1)
def lock() -> dict:
    config = json.loads(checked_path(ROOT, LOCK_NAME).read_text(encoding='utf-8'))
    if (config.get('format') != 1 or config.get('revision') != '2026-12-11-continuation-icons-v1'
            or config.get('snapshot') != CAPSULE or config.get('source_commit') != SOURCE_COMMIT
            or config.get('ledger_path') != LEDGER or len(config.get('bindings', ())) != 385
            or len(config.get('parts', {})) != 372 or len(config.get('outputs', {})) != 426):
        raise ValueError('Unreviewed continuation-art source or inventory')
    rows = config['bindings']
    if (Counter(row['kind'] for row in rows) != Counter(KINDS)
            or len({(row['kind'], row['id']) for row in rows}) != 385
            or {row['editable_source'] for row in rows if row['editable_source'].startswith('src/runtime/')}
            != set(config['parts'])):
        raise ValueError('Continuation-art binding inventory changed')
    relocation = config.get('external_artwork')
    expected_relocation = {
        'format': 1, 'root': ARTWORK_ROOT, 'snapshot_prefix': 'source/' + ARTWORK_PREFIX,
        'external_prefix': ARTWORK_PREFIX, 'file_count': 346, 'total_bytes': 833907297,
        'inventory_sha256': ARTWORK_INVENTORY_SHA256, 'role': 'audited-artwork-source-inputs',
        'record': RELOCATION_RECORD,
    }
    selected = {name: record for name, record in config['source_files'].items()
                if name.startswith(ARTWORK_PREFIX)}
    inventory = json.dumps(selected, sort_keys=True, separators=(',', ':')).encode('utf-8')
    if (relocation != expected_relocation or len(selected) != 346
            or sum(record['size'] for record in selected.values()) != 833907297
            or sha(inventory) != ARTWORK_INVENTORY_SHA256
            or any(record['snapshot'] != 'source/' + name for name, record in selected.items())):
        raise ValueError('Unreviewed continuation-art external source relocation')
    successor = config.get('documentation_successor', {})
    if (set(successor) != {'path', 'before_sha256', 'sha256', 'owner', 'record'}
            or successor['path'] != 'AGENTS.md'
            or successor['before_sha256'] != '0872eb8240d71d8286150ab883995af1c40c733bd3c857a9114860ff3f333f3a'
            or not re.fullmatch(r'[0-9a-f]{64}', successor['sha256'])
            or successor['owner'] != 'build_integration_manifest.build_documentation_csv'
            or successor['record'] != RELOCATION_RECORD):
        raise ValueError('Unreviewed continuation-art documentation successor')
    return config


def exact_case_path(base: Path, relative: str) -> Path:
    path = checked_path(base, relative)
    current = base
    for component in Path(relative).parts:
        try:
            names = {item.name for item in current.iterdir()}
        except OSError as error:
            raise ValueError('Continuation-art external artwork source is unavailable: ' + str(current)) from error
        if component not in names:
            if component.casefold() in {name.casefold() for name in names}:
                raise ValueError('Continuation-art external artwork source casing differs: ' + str(path))
            raise ValueError('Continuation-art external artwork source is unavailable: ' + str(path))
        current /= component
    return path


def external_artwork_path(record: dict) -> Path | None:
    snapshot = record.get('snapshot', '')
    prefix = 'source/' + ARTWORK_PREFIX
    if not isinstance(snapshot, str):
        raise ValueError('Invalid continuation-art snapshot path')
    canonical = Path(snapshot.replace('\\', '/')).as_posix()
    if not canonical.casefold().startswith(prefix.casefold()):
        return None
    name = snapshot.removeprefix('source/')
    config = lock()
    if snapshot != canonical or not snapshot.startswith(prefix) or config['source_files'].get(name) != record:
        raise ValueError('Unreviewed continuation-art external source record: ' + snapshot)
    root = Path(config['external_artwork']['root'])
    anchor = Path(root.anchor)
    root = exact_case_path(anchor, root.relative_to(anchor).as_posix())
    return exact_case_path(root, name)


def frozen(record: dict) -> bytes:
    external = external_artwork_path(record)
    path = external if external is not None else checked_path(checked_path(ROOT, CAPSULE), record['snapshot'])
    try:
        data = path.read_bytes()
    except OSError as error:
        if external is not None:
            raise ValueError('Continuation-art external artwork source is unavailable: ' + str(path)) from error
        raise
    if sha(data) != record['sha256'] or len(data) != record['size']:
        raise ValueError('Continuation-art snapshot drift: ' + record['snapshot'])
    return data


def tokens(data: bytes) -> list[str]:
    text = data.decode('utf-8-sig')
    result, end = [], 0
    for match in LEXER.finditer(text):
        if match.start() != end:
            raise ValueError('Unrecognized continuation-art script token')
        value, end = match.group(), match.end()
        if not value.isspace() and not value.startswith('#'):
            result.append(value[1:-1] if value.startswith('"') else value)
    if end != len(text):
        raise ValueError('Unrecognized trailing continuation-art script token')
    return result


def parse(data: bytes) -> tuple:
    words, position = tokens(data), 0

    def block(nested=False):
        nonlocal position
        result = []
        while position < len(words):
            key = words[position]
            position += 1
            if key == '}':
                if not nested:
                    raise ValueError('Unexpected continuation-art closing brace')
                return tuple(result)
            if position < len(words) and words[position] in ('=', '>', '<', '>=', '<=', '!=', '=='):
                operator = words[position]
                position += 1
                if position >= len(words):
                    raise ValueError('Missing continuation-art script value')
                value = words[position]
                position += 1
                result.append((key, operator, block(True) if value == '{' else value))
            else:
                result.append((key, None, None))
        if nested:
            raise ValueError('Unclosed continuation-art script block')
        return tuple(result)

    return block()


def scalar(block: tuple, name: str) -> str:
    values = [value for key, operator, value in block if key == name and operator == '=']
    if len(values) != 1 or not isinstance(values[0], str):
        raise ValueError('Expected one continuation-art scalar: ' + name)
    return values[0]


def verify_art_only(before: bytes, after: bytes, bindings: list[dict], fragment=False) -> None:
    expected_changes = Counter((row['field'], row['old_reference'], row['new_reference']) for row in bindings)
    left, right = tokens(before), tokens(after)
    actual_changes = Counter()
    if len(left) != len(right):
        raise ValueError('Continuation-art changed script structure')
    for index, (old, new) in enumerate(zip(left, right)):
        if old == new:
            continue
        if index < 2 or left[index - 1] != '=' or left[index - 2] not in ('icon', 'picture'):
            raise ValueError('Continuation-art changed a non-artwork token')
        actual_changes[(left[index - 2], old, new)] += 1
    if actual_changes != expected_changes:
        raise ValueError('Continuation-art field substitutions differ from selected bindings')
    if fragment:
        return
    expected = {(row['kind'], row['id']): row for row in bindings}
    seen = set()

    def visit(block: tuple):
        for key, operator, value in block:
            if not isinstance(value, tuple):
                continue
            identifier = scalar(value, 'id') if key == 'focus' else key
            matches = [identity for identity in expected if identity[1] == identifier]
            for identity in matches:
                row = expected[identity]
                if identity in seen or scalar(value, row['field']) != row['new_reference']:
                    raise ValueError('Wrong or duplicated continuation-art consumer: ' + identifier)
                seen.add(identity)
            visit(value)

    visit(parse(after))
    if seen != set(expected):
        raise ValueError('Missing continuation-art content binding')


@lru_cache(maxsize=1)
def build_outputs() -> dict[str, bytes]:
    config = lock()
    for name, digest in {**config['preserved_locks'], **config.get('preserved_runtime', {})}.items():
        if sha(checked_path(ROOT, name).read_bytes()) != digest:
            raise ValueError('Preserved continuation-art input changed: ' + name)
    source = json.loads(frozen(config['source_manifest']).decode('utf-8-sig'))
    source_rows = {(row['kind'], row['id']): row for row in source['changed']}
    if (Counter(row['kind'] for row in source_rows.values()) != Counter(KINDS)
            or len(source['generation_records']) != 341
            or source['intentionally_retained'] != config['retained_bindings']
            or len(config['retained_bindings']) != 24 or len(config['source_files']) != 1120):
        raise ValueError('Donor continuation-art manifest inventory changed')
    for record in config['source_files'].values():
        frozen(record)
    for row in source_rows.values():
        if (row['runtime_sha256'] != config['source_files'][row['texture']]['sha256']
                or row['source_sha256'] != config['source_files'][row['selected_original']]['sha256']):
            raise ValueError('Continuation-art runtime or selected PNG source provenance changed: ' + row['id'])
    for row in source['generation_records']:
        if (row['selected_sha256'] != config['source_files'][row['selected_original']]['sha256']
                or row.get('generation_tool', row.get('tool')) != 'built-in image_gen.imagegen'
                or not row.get('prompt') or row.get('date') != '2026-12-11'):
            raise ValueError('Continuation-art actual generation record changed: ' + row['key'])
    grouped = defaultdict(list)
    for row in config['bindings']:
        donor = source_rows[(row['kind'], row['id'])]
        for field in ('field', 'old_reference', 'new_reference', 'new_sprite', 'texture'):
            if row[field] != donor[field]:
                raise ValueError('Continuation-art binding lost donor provenance: ' + row['id'])
        grouped[row['runtime_output']].append(row)
    outputs = {}
    for name, record in config['outputs'].items():
        outputs[name] = frozen(record['after'])
        if record['before'] is not None:
            verify_art_only(frozen(record['before']), outputs[name], grouped[name])
        elif name != REGISTRY and name not in {row['texture'] for row in config['bindings']}:
            raise ValueError('Unreviewed new continuation-art runtime path: ' + name)
    if len(grouped) != 40 or len([row for row in config['outputs'].values() if row['before'] is None]) != 386:
        raise ValueError('Continuation-art runtime scope changed')
    for name, record in config['parts'].items():
        rows = [row for row in config['bindings'] if row['editable_source'] == name]
        verify_art_only(frozen(record['before']), frozen(record['after']), rows, fragment=True)
    registry_source = frozen(config['source_files'][REGISTRY])
    old, new = DONOR_OVERLAY.encode(), SHARED_OVERLAY.encode()
    if registry_source.count(old) != 414 or outputs[REGISTRY] != registry_source.replace(old, new):
        raise ValueError('Continuation-art registry changed beyond the shared-overlay path adaptation')
    return outputs


def historical_bytes(relative: str | Path, data: bytes) -> bytes:
    name = name_of(relative)
    record = lock()['outputs'].get(name)
    if record is not None and record['before'] is not None and sha(data) == record['after']['sha256']:
        if data != build_outputs()[name]:
            raise ValueError('Continuation-art final-output proof failed: ' + name)
        return frozen(record['before'])
    return data


def finalize_one(relative: str | Path, data: bytes) -> bytes:
    name = name_of(relative)
    record = lock()['outputs'].get(name)
    if record is None:
        return data
    expected = build_outputs()[name]
    allowed = (expected,) if record['before'] is None else (frozen(record['before']), expected)
    if data not in allowed:
        raise ValueError('Unreviewed continuation-art predecessor: ' + name)
    return expected


def verify_assets(outputs: dict[str, bytes]) -> None:
    config = lock()
    expected_sprites = {}
    for row in config['bindings']:
        data = outputs[row['texture']]
        donor = config['source_files'][row['texture']]
        if data != frozen(donor) or data[:4] != b'DDS ' or len(data) < 128:
            raise ValueError('Continuation-art DDS differs from selected donor: ' + row['texture'])
        header = struct.unpack('<31I', data[4:128])
        width, height = DIMENSIONS[row['kind']]
        if (header[0] != 124 or (header[3], header[2]) != (width, height)
                or header[18:26] != (32, 65, 0, 32, 0x00FF0000, 0x0000FF00, 0x000000FF, 0xFF000000)
                or header[6] not in (0, 1) or len(data) != 128 + width * height * 4
                or min(data[131::4]) != 0 or max(data[131::4]) == 0):
            raise ValueError('Continuation-art DDS format, alpha or size differs: ' + row['texture'])
        if row['new_sprite'] in expected_sprites:
            raise ValueError('Duplicate continuation-art sprite')
        expected_sprites[row['new_sprite']] = row['texture']
        if row['kind'] == 'focus':
            expected_sprites[row['new_sprite'] + '_shine'] = row['texture']
    parsed = parse(outputs[REGISTRY])
    if len(parsed) != 1 or parsed[0][:2] != ('spriteTypes', '='):
        raise ValueError('Invalid continuation-art sprite registry')
    found = {}
    for key, operator, block in parsed[0][2]:
        if key.lower() != 'spritetype' or operator != '=' or not isinstance(block, tuple):
            raise ValueError('Unexpected continuation-art registry entry')
        name = scalar(block, 'name')
        if name in found or expected_sprites.get(name) != scalar(block, 'texturefile'):
            raise ValueError('Wrong or duplicate continuation-art sprite binding: ' + name)
        found[name] = block
        if name.endswith('_shine'):
            animations = [value for key, _, value in block if key == 'animation']
            if scalar(block, 'effectFile') != 'gfx/FX/buttonstate.lua' or len(animations) != 2:
                raise ValueError('Continuation-art shine shader or frame layout changed')
            for animation in animations:
                if (scalar(animation, 'animationmaskfile') != expected_sprites[name]
                        or scalar(animation, 'animationtexturefile') != SHARED_OVERLAY):
                    raise ValueError('Continuation-art shine image chain changed')
    if set(found) != set(expected_sprites) or len(found) != 592:
        raise ValueError('Continuation-art sprite coverage differs')
    for root_text in config['reference_roots']:
        root = Path(root_text)
        if not (root / 'interface').is_dir():
            raise ValueError('Continuation-art collision source is unavailable: ' + root_text)
        if root.resolve() != ROOT.resolve():
            for name, record in config['outputs'].items():
                if record['before'] is None and checked_path(root, name).exists():
                    raise ValueError('New continuation-art path shadows a host file: ' + name)
        for path in (root / 'interface').rglob('*.gfx'):
            if root.resolve() == ROOT.resolve() and path.relative_to(root).as_posix() == REGISTRY:
                continue
            words = tokens(path.read_bytes())
            names = {words[index + 2] for index in range(len(words) - 2)
                     if words[index:index + 2] == ['name', '=']}
            if names & expected_sprites.keys():
                raise ValueError('Continuation-art sprite collision: ' + str(path))
    provider = checked_path(Path(config['vanilla_root']), SHARED_OVERLAY)
    if sha(provider.read_bytes()) != config['shared_overlay_sha256']:
        raise ValueError('Retained shared shine provider changed')
    #20261211_kpopmodder: Keep the vanilla logical Lua key while verifying its physical shader/include providers.
    for name, digest in config['shared_effect_providers'].items():
        if sha(checked_path(Path(config['vanilla_root']), name).read_bytes()) != digest:
            raise ValueError('Retained shared shine effect provider changed: ' + name)


@lru_cache(maxsize=1)
def original_expected_ledger() -> bytes:
    config, outputs = lock(), build_outputs()
    baseline = frozen(config['ledger_before'])
    reader = csv.DictReader(io.StringIO(baseline.decode('utf-8'), newline=''))
    fields = reader.fieldnames
    if not fields:
        raise ValueError('Continuation-art provenance schema is absent')
    lines, cursor, seen = baseline.splitlines(keepends=True), reader.line_num, set()
    chunks = [b''.join(lines[:cursor])]
    prior = {name for name, record in config['outputs'].items() if record['before'] is not None}
    for row in reader:
        raw, cursor = b''.join(lines[cursor:reader.line_num]), reader.line_num
        paths = row['output_path'].split(' | ')
        affected = set(paths) & prior
        if not affected:
            chunks.append(raw)
            continue
        if seen & affected:
            raise ValueError('Duplicate continuation-art provenance output')
        seen |= affected
        if len(paths) == 1:
            name = paths[0]
            if row['output_sha256'].lower() != config['outputs'][name]['before']['sha256']:
                raise ValueError('Continuation-art provenance predecessor changed: ' + name)
            row['output_sha256'] = sha(outputs[name]).upper()
        else:
            hashes = dict(value.split('=', 1) for value in row['output_sha256'].split(' | '))
            if set(hashes) != set(paths):
                raise ValueError('Malformed native continuation-art provenance')
            for name in affected:
                if hashes[name].lower() != config['outputs'][name]['before']['sha256']:
                    raise ValueError('Native continuation-art provenance predecessor changed: ' + name)
                hashes[name] = sha(outputs[name]).upper()
            row['output_sha256'] = ' | '.join(name + '=' + hashes[name] for name in paths)
        row['reason'] += ('; 2026-12-11 selected continuation AI artwork: ' + LOCK_NAME
                          + '; source=' + SOURCE_COMMIT + '; gameplay, original artwork and prior source pins retained')
        stream = io.StringIO(newline='')
        csv.DictWriter(stream, fieldnames=fields, lineterminator='\n').writerow(row)
        chunks.append(stream.getvalue().encode('utf-8'))
    if seen != prior:
        raise ValueError('Continuation-art existing provenance outputs are missing')
    for name, record in sorted(config['outputs'].items()):
        if record['before'] is not None:
            continue
        source = config['source_files'][name]
        row = {field: '' for field in fields}
        row.update(source_path=name, integration_class=record['classification'], status='SHIPPED',
                   exact_path_rt56_collision='no', output_path=name,
                   reason='Selected HOK continuation AI artwork; isolated payload/sprite; ' + LOCK_NAME,
                   donor_sha256=source['sha256'].upper(), output_sha256=sha(outputs[name]).upper(),
                   donor_source_commit=SOURCE_COMMIT, donor_source_sha256=source['sha256'].upper(),
                   donor_source_checkout='reviewed-committed-source',
                   artwork_source_kind='AI-generated donor continuation artwork; compatibility selection',
                   artwork_source_base_commit=SOURCE_COMMIT,
                   artwork_source_sha256=source['sha256'].upper())
        stream = io.StringIO(newline='')
        csv.DictWriter(stream, fieldnames=fields, lineterminator='\n').writerow(row)
        chunks.append(stream.getvalue().encode('utf-8'))
    return b''.join(chunks)


@lru_cache(maxsize=1)
def expected_ledger() -> bytes:
    #20261211_kpopmodder: Advance only the pinned AGENTS hash cell after the unchanged artwork provenance edition.
    baseline = original_expected_ledger()
    successor = lock()['documentation_successor']
    if sha(checked_path(ROOT, successor['path']).read_bytes()) != successor['sha256']:
        raise ValueError('Continuation-art documentation source drift: AGENTS.md')
    reader = csv.DictReader(io.StringIO(baseline.decode('utf-8'), newline=''))
    fields = reader.fieldnames
    if not fields:
        raise ValueError('Continuation-art documentation provenance schema is absent')
    lines, cursor, seen = baseline.splitlines(keepends=True), reader.line_num, False
    chunks = [b''.join(lines[:cursor])]
    for row in reader:
        raw, cursor = b''.join(lines[cursor:reader.line_num]), reader.line_num
        if row['source_path'] != successor['path']:
            chunks.append(raw)
            continue
        if (seen or row['output_path'] != successor['path']
                or row['integration_class'] != 'OVERRIDE' or row['status'] != 'SHIPPED'
                or row['exact_path_rt56_collision'] != 'no'
                or row['output_sha256'].lower() != successor['before_sha256']):
            raise ValueError('Continuation-art documentation provenance predecessor changed')
        seen = True
        row['output_sha256'] = successor['sha256'].upper()
        stream = io.StringIO(newline='')
        csv.DictWriter(stream, fieldnames=fields, lineterminator='\n').writerow(row)
        chunks.append(stream.getvalue().encode('utf-8'))
    if not seen:
        raise ValueError('Continuation-art documentation provenance row is missing')
    return b''.join(chunks)


def historical_ledger_bytes(data: bytes) -> bytes:
    return frozen(lock()['ledger_before']) if data in (original_expected_ledger(), expected_ledger()) else data


def ledger_bytes(data: bytes) -> bytes:
    expected = expected_ledger()
    if data not in (frozen(lock()['ledger_before']), original_expected_ledger(), expected):
        raise ValueError('Continuation-art refuses unrelated provenance changes')
    return expected


def apply_sources() -> int:
    outputs, config, pending = build_outputs(), lock(), []
    generated = {row['runtime_output'] for row in config['bindings']
                 if row['editable_source'].startswith('src/runtime/')}
    for name, record in {**config['outputs'], **config['parts']}.items():
        path, expected = checked_path(ROOT, name), frozen(record['after'])
        allowed = (expected,) if record['before'] is None else (frozen(record['before']), expected)
        if path.exists() and (not path.is_file() or path.read_bytes() not in allowed):
            raise ValueError('Independently changed continuation-art source/output: ' + name)
        if not path.exists() and record['before'] is not None:
            raise ValueError('Missing continuation-art predecessor: ' + name)
        if name not in generated and (not path.exists() or path.read_bytes() != expected):
            pending.append((path, expected))
    for path, data in pending:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
    return len(pending)


def verify_runtime() -> None:
    outputs = build_outputs()
    for name, expected in outputs.items():
        if checked_path(ROOT, name).read_bytes() != expected:
            raise ValueError('Continuation-art output is stale: ' + name)
    for name, record in lock()['parts'].items():
        if checked_path(ROOT, name).read_bytes() != frozen(record['after']):
            raise ValueError('Continuation-art fragment is stale: ' + name)
    verify_assets(outputs)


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
            print(f'PASS continuation-art sources: {apply_sources()} written; assemble with build_runtime.py --write')
            return 0
        verify_runtime()
        if args.ledger_check or args.ledger_apply:
            path = checked_path(ROOT, LEDGER)
            current, expected = path.read_bytes(), expected_ledger()
            if args.ledger_apply and current != expected:
                if current not in (frozen(lock()['ledger_before']), original_expected_ledger()):
                    raise ValueError('Continuation-art refuses an independently changed ledger')
                path.write_bytes(expected)
            elif current != expected:
                raise ValueError('Continuation-art provenance is stale')
        print('PASS continuation-art: 385 bindings, 372 fragments, 426 runtime outputs, 592 isolated sprites')
        print('RUNTIME NOT PROVEN: RT56 focus/shine/idea/decision UI, progression, saves and multiplayer.')
        return 0
    except (OSError, ValueError, KeyError, TypeError, struct.error) as error:
        print('ERROR: ' + str(error), file=sys.stderr)
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
