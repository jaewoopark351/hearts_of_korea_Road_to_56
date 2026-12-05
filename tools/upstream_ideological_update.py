#!/usr/bin/env python3
#20261205_kpopmodder: Preserve the selected ideological rewards, prose and callups as an exact reversible successor.
"""Read-only successor checks and a narrowly scoped provenance overlay."""

from __future__ import annotations

import argparse
import base64
import csv
from functools import lru_cache
import hashlib
import io
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
LOCK = ROOT / 'tools/hok_ideological_update_lock.json'
TOPICS = ('communist_development', 'communist_governance', 'communist_policy',
          'fascist_followup', 'fascist_mobilization', 'fascist_procurement', 'fascist_staff')
OLD = frozenset((
    'common/national_focus/korea.txt',
    'common/ideas/HOK_KOR_communist_development.txt',
    'common/ideas/HOK_KOR_fascist_mobilization.txt',
    *(f'localisation/{lang}/HOK_KOR_{topic}_l_{lang}.yml'
      for lang in ('english', 'korean') for topic in TOPICS),
    *(f'localisation/{lang}/korea_focus_l_{lang}.yml' for lang in ('english', 'korean')),
    *(f'gfx/interface/ideas/HOK_KOR/fascist_mobilization/nrsc_manpower_administration_{n}.dds'
      for n in (1, 2)),
))
NEW = frozenset((
    *(f'common/ideas/HOK_KOR_political_mobilization__{n:03}_HOK_KOR_{name}.txt'
      for n, name in enumerate(('yeo_worker_peasant_mandate', 'yeo_cooperative_confidence',
                                'pak_production_mobilization', 'pak_central_plan_authority'), 1)),
    'common/on_actions/HOK_KOR_mma_callup_on_actions.txt',
    'common/scripted_effects/HOK_KOR_mma_callup_effects.txt',
    'common/scripted_triggers/HOK_KOR_mma_callup_triggers.txt',
    'events/HOK_KOR_mma_callup.txt',
    'interface/HOK_KOR_mma_callup_event_pictures.gfx',
    'gfx/event_pictures/HOK_KOR/mma_callup/report_event_korean_war_march.dds',
    *(f'localisation/{lang}/HOK_KOR_{topic}_l_{lang}.yml'
      for lang in ('english', 'korean') for topic in ('mma_callup', 'political_mobilization')),
))
TRANSLATIONS = frozenset(name for name in OLD | NEW if name.startswith('localisation/english/'))
#20261205_kpopmodder: Keep the later shared MMA photo replacement separate from the original 35-output source contract.
PHOTO = frozenset((
    'gfx/event_pictures/HOK_KOR/mma_callup/report_event_korean_war_march.dds',
    'interface/HOK_KOR_mma_callup_event_pictures.gfx',
))
PHOTO_LOCK_NAME = 'tools/hok_mma_photo_update_lock.json'


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def name_of(relative: str | Path) -> str:
    path = Path(relative)
    if path.is_absolute():
        path = path.resolve().relative_to(ROOT)
    if '..' in path.parts:
        raise ValueError('Ideological path escapes repository')
    return path.as_posix()


@lru_cache(maxsize=1)
def lock() -> dict:
    result = json.loads(LOCK.read_text(encoding='utf-8'))
    if (result.get('version') != 1 or set(result.get('outputs', {})) != OLD | NEW
            or result.get('source_kind') != 'reviewed-working-tree-snapshot'
            or result.get('source_commit') != 'c67b3f58ce03fd8a2b40b6a279efdb9fa568f71c'
            or result.get('rt56_manifest') != '5733458096425594575'):
        raise ValueError('Unreviewed ideological source or output inventory')
    #20261205_kpopmodder: Preserve the exact selected English working-tree wording source separately from Korean donor inputs.
    translation = result.get('translation_source', {})
    if (set(result.get('translation_files', {})) != TRANSLATIONS
            or translation.get('source_commit') != '8f12d08001b99758dbb725fbf4476b6a61447909'
            or translation.get('source_kind') != 'reviewed-working-tree-snapshot'
            or translation.get('dirty') is not True):
        raise ValueError('Unreviewed ideological English translation source or inventory')
    return result


def snapshot(record: dict) -> bytes:
    base = (ROOT / lock()['snapshot']).resolve()
    relative = Path(record['snapshot'])
    if relative.is_absolute() or '..' in relative.parts:
        raise ValueError('Ideological snapshot escapes its capsule')
    path = base / relative
    if any(part.is_symlink() or getattr(part, 'is_junction', lambda: False)()
           for part in (path, *path.parents) if part != base.parent):
        raise ValueError('Linked ideological snapshot is not allowed')
    if not path.resolve().is_relative_to(base):
        raise ValueError('Ideological snapshot escapes its capsule')
    data = path.read_bytes()
    if len(data) != record['size'] or sha(data) != record['sha256']:
        raise ValueError('Ideological snapshot drift: ' + record['snapshot'])
    return data


@lru_cache(maxsize=1)
def build_original_outputs() -> dict[str, bytes]:
    config = lock()
    for record in config['donor_files'].values():
        snapshot(record)
    #20261205_kpopmodder: Verify the maintained English source metadata and all ten selected original files before generating outputs.
    translation_manifest = json.loads(snapshot(config['translation_manifest']).decode('utf-8'))
    if (translation_manifest['source'] != config['translation_source']
            or translation_manifest['files'] != config['translation_files']):
        raise ValueError('Ideological translation metadata and file pins disagree')
    for record in config['translation_files'].values():
        snapshot(record)
    result = {}
    for name, record in config['outputs'].items():
        source = snapshot(config['source_files'][record['source']])
        parts, cursor = [], 0
        for edit in record['edits']:
            start, end = edit['start'], edit['end']
            before = base64.b64decode(edit['before'], validate=True)
            after = base64.b64decode(edit['after'], validate=True)
            if (type(start) is not int or type(end) is not int
                    or not cursor <= start <= end <= len(source)
                    or source[start:end] != before):
                raise ValueError('Ideological bounded transition drift: ' + name)
            parts.extend((source[cursor:start], after))
            cursor = end
        data = b''.join((*parts, source[cursor:]))
        if len(data) != record['size'] or sha(data) != record['sha256']:
            raise ValueError('Ideological generated output drift: ' + name)
        result[name] = data
    return result


#20261205_kpopmodder: Verify the bounded photo successor without changing the original ideological or translation pins.
@lru_cache(maxsize=1)
def photo_lock() -> dict:
    result = json.loads((ROOT / PHOTO_LOCK_NAME).read_text(encoding='utf-8'))
    if (result.get('version') != 1 or set(result.get('outputs', {})) != PHOTO
            or result.get('source_commit') != 'c67b3f58ce03fd8a2b40b6a279efdb9fa568f71c'
            or result.get('source_kind') != 'reviewed-working-tree-snapshot'
            or result.get('rt56_manifest') != '5733458096425594575'
            or result.get('original_lock') != 'tools/hok_ideological_update_lock.json'
            or sha(LOCK.read_bytes()) != result.get('original_lock_sha256')):
        raise ValueError('Unreviewed MMA photo source, output inventory or original lock')
    return result


def photo_snapshot(record: dict) -> bytes:
    base = (ROOT / photo_lock()['snapshot']).resolve()
    relative = Path(record['snapshot'])
    if relative.is_absolute() or '..' in relative.parts:
        raise ValueError('MMA photo snapshot escapes its capsule')
    path = base / relative
    if any(part.is_symlink() or getattr(part, 'is_junction', lambda: False)()
           for part in (path, *path.parents) if part != base.parent):
        raise ValueError('Linked MMA photo snapshot is not allowed')
    if not path.resolve().is_relative_to(base):
        raise ValueError('MMA photo snapshot escapes its capsule')
    data = path.read_bytes()
    if len(data) != record['size'] or sha(data) != record['sha256']:
        raise ValueError('MMA photo snapshot drift: ' + record['snapshot'])
    return data


@lru_cache(maxsize=1)
def build_outputs() -> dict[str, bytes]:
    result = dict(build_original_outputs())
    config = photo_lock()
    for record in config['input_files'].values():
        photo_snapshot(record)
    for name, record in config['outputs'].items():
        before, after = photo_snapshot(record['before']), photo_snapshot(record['after'])
        if result[name] != before or sha(before) != lock()['outputs'][name]['sha256']:
            raise ValueError('MMA photo predecessor differs from original output: ' + name)
        if name.endswith('.gfx'):
            tokens = lambda raw: re.sub(r'\s+', '', re.sub(r'#[^\r\n]*', '', raw.decode('utf-8-sig')))
            if tokens(before) != tokens(after):
                raise ValueError('MMA photo registry changes non-comment tokens')
        elif (len(before) != 147968 or len(after) != len(before)
              or after[:128] != before[:128] or after[131::4] != before[131::4]):
            raise ValueError('MMA photo DDS size, header or alpha contract changed')
        result[name] = after
    return result


def photo_historical_bytes(relative: str | Path, data: bytes) -> bytes:
    name = name_of(relative)
    if name in PHOTO and data == build_outputs()[name]:
        return photo_snapshot(photo_lock()['outputs'][name]['before'])
    return data


def preflight_photo_outputs() -> list[tuple[Path, bytes]]:
    """Read all 35 current outputs before writing only exact original/revised photo files."""
    outputs = build_outputs()
    from english_alignment import historical_bytes as alignment_historical
    pending = []
    for name, expected in outputs.items():
        path = ROOT / name
        current = alignment_historical(name, path.read_bytes())
        allowed = (build_original_outputs()[name], expected) if name in PHOTO else (expected,)
        if current not in allowed:
            raise ValueError('MMA photo update refuses independently changed output: ' + name)
        if current != expected:
            pending.append((path, expected))
    if any(name_of(path) not in PHOTO for path, _ in pending):
        raise ValueError('MMA photo update attempts an unrelated runtime write')
    return pending


def previous_bytes(name: str) -> bytes:
    return snapshot(lock()['source_files'][lock()['outputs'][name]['source']])


def historical_bytes(relative: str | Path, data: bytes) -> bytes:
    """Reverse only exact reviewed existing outputs, including the two image payloads."""
    from english_alignment import historical_bytes as alignment_historical
    data = alignment_historical(relative, data)
    name = name_of(relative)
    if name in OLD and sha(data) == lock()['outputs'][name]['sha256']:
        if data != build_outputs()[name]:
            raise ValueError('Ideological final-output proof failed: ' + name)
        return previous_bytes(name)
    return data


def finalize_one(relative: str | Path, data: bytes) -> bytes:
    #20261205_kpopmodder: Preserve the exact later English alignment without changing original ideological pins.
    from english_alignment import finalize_one as alignment_finalize, historical_bytes as alignment_historical
    data = alignment_historical(relative, data)
    name = name_of(relative)
    #20261205_kpopmodder: Retain the exact photo successor when an existing owner finalizes its project-owned sprite or payload.
    if name in PHOTO:
        final = build_outputs()[name]
        if data not in (build_original_outputs()[name], final):
            raise ValueError('Unreviewed MMA photo predecessor: ' + name)
        return final
    if name not in OLD:
        return alignment_finalize(relative, data)
    final = build_outputs()[name]
    if data not in (previous_bytes(name), final):
        raise ValueError('Unreviewed ideological predecessor: ' + name)
    return alignment_finalize(relative, final)


def finalize_outputs(outputs: dict, *, owner: str) -> dict:
    result = {name: finalize_one(name, data) for name, data in outputs.items()}
    if owner == 'focus':
        path_keys = bool(result) and isinstance(next(iter(result)), Path)
        for name in sorted(NEW):
            result[Path(name) if path_keys else name] = build_outputs()[name]
    return result


def verify_runtime() -> None:
    from english_alignment import historical_bytes as alignment_historical
    for name, expected in build_outputs().items():
        if alignment_historical(name, (ROOT / name).read_bytes()) != expected:
            raise ValueError('Ideological runtime mismatch: ' + name)
    for topic in (*TOPICS, 'korea_focus', 'mma_callup', 'political_mobilization'):
        channels = []
        for lang in ('english', 'korean'):
            stem = topic if topic == 'korea_focus' else 'HOK_KOR_' + topic
            raw = build_outputs()[f'localisation/{lang}/{stem}_l_{lang}.yml']
            text = raw.decode('utf-8-sig')
            if not raw.startswith(b'\xef\xbb\xbf') or not text.startswith(f'l_{lang}:'):
                raise ValueError('Ideological locale BOM/header drift: ' + stem)
            if lang == 'english' and re.search('[\uac00-\ud7a3]', text):
                raise ValueError('Ideological English channel contains Korean prose: ' + stem)
            keys = re.findall(r'^\s+([\w.]+):\d\s+"', text, re.M)
            if len(set(keys)) != len(keys):
                raise ValueError('Ideological duplicate locale keys: ' + stem)
            channels.append(set(keys))
        if channels[0] != channels[1]:
            raise ValueError('Ideological bilingual key mismatch: ' + stem)


def _encode_row(row: dict, fields: list[str]) -> bytes:
    stream = io.StringIO(newline='')
    csv.DictWriter(stream, fieldnames=fields, lineterminator='\n').writerow(row)
    return stream.getvalue().encode('utf-8')


def original_expected_ledger() -> bytes:
    """Change the 21 reviewed existing rows and add only the 14 selected runtime files."""
    config = lock()
    baseline = snapshot(config['ledger_before'])
    reader = csv.DictReader(io.StringIO(baseline.decode('utf-8'), newline=''))
    fields = reader.fieldnames
    if not fields:
        raise ValueError('Ideological ledger schema absent')
    lines, start, seen = baseline.splitlines(keepends=True), reader.line_num, set()
    chunks = [b''.join(lines[:start])]
    reason = ('; 2026-12-05 ideological rewards, prose and manpower callups: '
              'tools/hok_ideological_update_lock.json; source=' + config['source_commit']
              + '+working-tree; original HOK authorship retained')
    for row in reader:
        raw, start = b''.join(lines[start:reader.line_num]), reader.line_num
        selected = set(row['output_path'].split(' | ')) & OLD
        if not selected:
            chunks.append(raw)
            continue
        if len(selected) != 1:
            raise ValueError('Ambiguous ideological ledger predecessor')
        name = selected.pop()
        record = config['outputs'][name]
        if name in seen or row['output_sha256'].lower() != record['previous_sha256']:
            raise ValueError('Ideological ledger predecessor drift: ' + name)
        seen.add(name)
        row['output_sha256'] = record['sha256'].upper()
        row['reason'] += reason + '; previous_output_sha256=' + record['previous_sha256']
        chunks.append(_encode_row(row, fields))
    if seen != OLD:
        raise ValueError('Missing ideological ledger predecessor rows: ' + str(sorted(OLD - seen)))
    for name in sorted(NEW):
        record, source = config['outputs'][name], config['donor_files'][name]
        row = {field: '' for field in fields}
        row.update(source_path=name, output_path=name, integration_class=record['classification'],
                   status='SHIPPED', exact_path_rt56_collision='no',
                   output_sha256=record['sha256'].upper(), donor_sha256=source['sha256'].upper(),
                   donor_source_sha256=source['sha256'].upper(), donor_source_commit=config['source_commit'],
                   donor_source_checkout='reviewed-working-tree-snapshot',
                   reason=reason.lstrip('; ') + '; source_snapshot=' + config['snapshot'] + '/' + source['snapshot'])
        chunks.append(_encode_row({field: row[field] for field in fields}, fields))
    return b''.join(chunks)


def expected_ledger() -> bytes:
    """Overlay only the two photo hashes/provenance notes on the preserved original ledger."""
    baseline = original_expected_ledger()
    config = photo_lock()
    if sha(baseline) != config['ledger_before_sha256']:
        raise ValueError('MMA photo ledger predecessor drift')
    reader = csv.DictReader(io.StringIO(baseline.decode('utf-8'), newline=''))
    fields = reader.fieldnames
    if not fields:
        raise ValueError('MMA photo ledger schema absent')
    lines, start, seen = baseline.splitlines(keepends=True), reader.line_num, set()
    chunks = [b''.join(lines[:start])]
    for row in reader:
        raw, start = b''.join(lines[start:reader.line_num]), reader.line_num
        name = row['output_path']
        if name not in PHOTO:
            chunks.append(raw)
            continue
        record = config['outputs'][name]
        if name in seen or row['output_sha256'].lower() != record['before']['sha256']:
            raise ValueError('MMA photo scoped ledger row drift: ' + name)
        seen.add(name)
        row['output_sha256'] = sha(build_outputs()[name]).upper()
        row['reason'] += ('; 2026-12-05 MMA enlistment-notice photo successor: '
                          + PHOTO_LOCK_NAME + '; original HOK and inherited Paradox frame credits retained'
                          + '; previous_output_sha256=' + record['before']['sha256']
                          + '; selected_donor_sha256=' + record['after']['sha256']
                          + '; source_snapshot=' + config['snapshot'] + '/' + record['after']['snapshot'])
        chunks.append(_encode_row(row, fields))
    if seen != PHOTO:
        raise ValueError('Missing MMA photo scoped ledger rows')
    return b''.join(chunks)


def historical_ledger_bytes(data: bytes) -> bytes:
    from english_alignment import historical_ledger_bytes as alignment_historical_ledger
    data = alignment_historical_ledger(data)
    return snapshot(lock()['ledger_before']) if data in (original_expected_ledger(), expected_ledger()) else data


def ledger_bytes(data: bytes) -> bytes:
    from english_alignment import historical_ledger_bytes as alignment_historical_ledger, ledger_bytes as alignment_ledger
    data = alignment_historical_ledger(data)
    expected = expected_ledger()
    if data not in (snapshot(lock()['ledger_before']), original_expected_ledger(), expected):
        raise ValueError('Ideological scoped ledger refuses unrelated row changes')
    return alignment_ledger(expected)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group(required=True)
    modes.add_argument('--check', action='store_true')
    modes.add_argument('--ledger-check', action='store_true')
    modes.add_argument('--ledger-apply', action='store_true')
    modes.add_argument('--apply-photo', action='store_true', help='Write only the two checked MMA photo successors after a full 35-output preflight')
    args = parser.parse_args()
    try:
        if args.apply_photo:
            pending = preflight_photo_outputs()
            for path, expected in pending:
                path.write_bytes(expected)
            print(f'PASS MMA photo successor: {len(pending)} of two bounded runtime files written')
        verify_runtime()
        if args.ledger_check or args.ledger_apply:
            path = ROOT / lock()['ledger_path']
            current = path.read_bytes()
            expected = ledger_bytes(current)
            if args.ledger_apply:
                path.write_bytes(expected)
            elif current != expected:
                raise ValueError('Ideological scoped ledger is stale')
            print('PASS ideological provenance: 21 existing rows and 14 additions; two photo successor rows')
        print('PASS ideological update: 35 exact outputs; bilingual key and encoding contracts')
        print('RUNTIME NOT PROVEN: compatibility UI, effects, callup cadence and save/load.')
        return 0
    except (OSError, ValueError, KeyError, TypeError) as error:
        print('ERROR: ' + str(error), file=sys.stderr)
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
