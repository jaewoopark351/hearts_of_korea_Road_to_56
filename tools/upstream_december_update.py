#!/usr/bin/env python3
#20261205_kpopmodder: Preserve the audited December donor delta as a bounded successor without changing historical source pins.
"""Checked December arsenal/submarine transition; no game or launcher mutation."""

from __future__ import annotations

import argparse
import base64
import csv
import hashlib
import io
import json
import re
import sys
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LOCK = ROOT / 'tools/hok_december_update_lock.json'
CALLBACK = 'common/on_actions/gookppong_on_actions.txt'
FOCUS = 'common/national_focus/korea.txt'
HISTORY = 'history/countries/KOR - Korea.txt'
OLD = frozenset((CALLBACK, FOCUS, HISTORY))
NEW = frozenset((
    'common/scripted_effects/HOK_KOR_democratic_arsenal_effects.txt',
    'common/scripted_effects/HOK_KOR_democratic_arsenal_allocation_effects.txt',
    'common/scripted_triggers/HOK_KOR_democratic_arsenal_allocation_triggers.txt',
    'events/HOK_KOR_democratic_arsenal.txt',
    'interface/HOK_KOR_democratic_arsenal.gfx',
    'gfx/event_pictures/HOK_KOR/democratic_arsenal/domestic.dds',
    'gfx/event_pictures/HOK_KOR/democratic_arsenal/news.dds',
    'localisation/english/HOK_KOR_democratic_arsenal_l_english.yml',
    'localisation/korean/HOK_KOR_democratic_arsenal_l_korean.yml',
    'common/scripted_effects/HOK_KOR_starting_submarines_effects.txt',
    'common/on_actions/HOK_KOR_starting_navy_on_actions.txt',
    'history/units/HOK_KOR_starting_submarines_mtg.txt',
    'history/units/HOK_KOR_starting_submarines_legacy.txt',
))


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def name_of(relative: str | Path) -> str:
    path = Path(relative)
    if path.is_absolute():
        path = path.resolve().relative_to(ROOT)
    name = path.as_posix()
    if '..' in path.parts:
        raise ValueError('December path escapes repository')
    return name


@lru_cache(maxsize=1)
def lock() -> dict:
    result = json.loads(LOCK.read_text(encoding='utf-8'))
    if (result.get('version') != 1 or set(result.get('outputs', {})) != OLD | NEW
            or result.get('source_commit') != '9346b3588ff1b08e1a57b1d392ce078ad6110933'
            or result.get('source_kind') != 'reviewed-working-tree-snapshot'
            or result.get('rt56_manifest') != '5733458096425594575'):
        raise ValueError('Unreviewed December source or output inventory')
    return result


def snapshot(record: dict) -> bytes:
    base = (ROOT / lock()['snapshot']).resolve()
    path = base / record['snapshot']
    if path.is_symlink() or not path.resolve().is_relative_to(base):
        raise ValueError('December snapshot escapes its source capsule')
    data = path.read_bytes()
    if len(data) != record['size'] or sha(data) != record['sha256']:
        raise ValueError('December snapshot drift: ' + record['snapshot'])
    return data


@lru_cache(maxsize=1)
def build_outputs() -> dict[str, bytes]:
    config = lock()
    for record in config['donor_files'].values():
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
                raise ValueError('December bounded transition drift: ' + name)
            parts.extend((source[cursor:start], after))
            cursor = end
        data = b''.join((*parts, source[cursor:]))
        if len(data) != record['size'] or sha(data) != record['sha256']:
            raise ValueError('December generated output drift: ' + name)
        result[name] = data
    return result


def previous_bytes(name: str) -> bytes:
    record = lock()['outputs'][name]
    return snapshot(lock()['source_files'][record['source']])


def historical_bytes(relative: str | Path, data: bytes) -> bytes:
    """Reverse only the independently checked exact December successor."""
    #20261205_kpopmodder: Remove only the exact subsequent ideological layer before checking the unchanged December ancestry.
    from upstream_ideological_update import historical_bytes as ideological_historical
    data = ideological_historical(relative, data)
    name = name_of(relative)
    if name in OLD and sha(data) == lock()['outputs'][name]['sha256']:
        if data != build_outputs()[name]:
            raise ValueError('December final-output proof failed: ' + name)
        return previous_bytes(name)
    return data


def finalize_one(relative: str | Path, data: bytes) -> bytes:
    #20261205_kpopmodder: Keep the ideological successor terminal while preserving every December source/output pin.
    from upstream_ideological_update import finalize_one as ideological_finalize
    from upstream_ideological_update import historical_bytes as ideological_historical
    name = name_of(relative)
    if name not in OLD:
        return ideological_finalize(relative, data)
    data = ideological_historical(relative, data)
    if data not in (previous_bytes(name), build_outputs()[name]):
        raise ValueError('Unreviewed December predecessor: ' + name)
    return ideological_finalize(relative, build_outputs()[name])


def finalize_outputs(outputs: dict, *, owner: str) -> dict:
    result = {name: finalize_one(name, data) for name, data in outputs.items()}
    if owner == 'focus':
        path_keys = bool(result) and isinstance(next(iter(result)), Path)
        for name in sorted(NEW):
            result[Path(name) if path_keys else name] = build_outputs()[name]
    #20261205_kpopmodder: Include the selected direct ideological/callup definitions only in the Korean focus output family.
    from upstream_ideological_update import finalize_outputs as ideological_finalize_outputs
    return ideological_finalize_outputs(result, owner=owner)


def verify_runtime(*, callback_predecessor: bool = False) -> None:
    #20261205_kpopmodder: Verify December bytes independently beneath the exact reviewed ideological successor.
    from upstream_ideological_update import historical_bytes as ideological_historical
    for name, data in build_outputs().items():
        current = ideological_historical(name, (ROOT / name).read_bytes())
        if current != data and not (callback_predecessor and name == CALLBACK and current == previous_bytes(name)):
            raise ValueError('December runtime mismatch: ' + name)
    verify_semantics()


def verify_semantics() -> None:
    outputs = build_outputs()
    if sha((ROOT / lock()['donor_asset_manifest']).read_bytes()) != lock()['donor_asset_manifest_sha256']:
        raise ValueError('December donor artwork provenance drift')
    priority = lock()['state_priority']
    allocation = outputs['common/scripted_effects/HOK_KOR_democratic_arsenal_allocation_effects.txt'].decode('utf-8-sig')
    actual = [int(x) for x in re.findall(r'^\t(\d+) = \{ HOK_KOR_arsenal_try_', allocation, re.M)]
    if actual != priority * 4:
        raise ValueError('December four-pass geographic priority drift')
    triggers = outputs['common/scripted_triggers/HOK_KOR_democratic_arsenal_allocation_triggers.txt'].decode('utf-8-sig')
    if [int(x) for x in re.findall(r'^\t\tstate = (\d+)', triggers, re.M)] != priority:
        raise ValueError('December homeland membership drift')
    for stem in ('mtg', 'legacy'):
        data = outputs[f'history/units/HOK_KOR_starting_submarines_{stem}.txt']
        if len(re.findall(rb'\bship\s*=\s*\{', data)) != 50:
            raise ValueError('December fifty-submarine count drift: ' + stem)
        fleets = data.split(b'task_force = {')[1:]
        if [len(re.findall(rb'\bship\s*=\s*\{', f)) for f in fleets] != [20, 20, 10]:
            raise ValueError('December task-force allocation drift: ' + stem)
    locales = []
    for lang in ('english', 'korean'):
        raw = outputs[f'localisation/{lang}/HOK_KOR_democratic_arsenal_l_{lang}.yml']
        text = raw.decode('utf-8-sig')
        if not raw.startswith(b'\xef\xbb\xbf') or not text.startswith(f'l_{lang}:'):
            raise ValueError('December locale BOM/header drift: ' + lang)
        keys = re.findall(r'^\s+(HOK_KOR_[\w.]+):\d\s+"', text, re.M)
        if len(keys) != 9 or len(set(keys)) != 9:
            raise ValueError('December locale key inventory drift: ' + lang)
        if lang == 'english' and re.search('[\uac00-\ud7a3]', text):
            raise ValueError('December English channel contains Korean prose')
        locales.append(set(keys))
    if locales[0] != locales[1]:
        raise ValueError('December bilingual key mismatch')


def ledger_bytes(previous: bytes) -> bytes:
    """Overlay exactly three ancestor rows and thirteen additions; keep other raw rows."""
    baseline = snapshot(lock()['ledger_before'])
    reader = csv.DictReader(io.StringIO(baseline.decode('utf-8'), newline=''))
    fields = reader.fieldnames
    if not fields:
        raise ValueError('December ledger schema absent')
    lines, chunks, start, seen = baseline.splitlines(keepends=True), [], reader.line_num, set()
    chunks.append(b''.join(lines[:start]))
    def encoded(row):
        stream = io.StringIO(newline='')
        csv.DictWriter(stream, fieldnames=fields, lineterminator='\n').writerow(row)
        return stream.getvalue().encode('utf-8')
    reason = '; 2026-12-05 arsenal and starting submarines: tools/hok_december_update_lock.json; source=9346b3588ff1b08e1a57b1d392ce078ad6110933+working-tree; original HOK authorship retained'
    for row in reader:
        raw, start = b''.join(lines[start:reader.line_num]), reader.line_num
        selected = set(row['output_path'].split(' | ')) & OLD
        if not selected:
            chunks.append(raw)
            continue
        if len(selected) != 1:
            raise ValueError('Ambiguous December ledger predecessor')
        name = selected.pop()
        record = lock()['outputs'][name]
        if name in seen or row['output_sha256'].lower() != record['previous_sha256']:
            raise ValueError('December ledger predecessor drift: ' + name)
        seen.add(name)
        row['output_sha256'] = record['sha256'].upper()
        row['reason'] += reason + '; previous_output_sha256=' + record['previous_sha256']
        chunks.append(encoded(row))
    if seen != OLD:
        raise ValueError('Missing December ledger predecessor rows')
    for name in sorted(NEW):
        record = lock()['outputs'][name]
        source = lock()['source_files'][record['source']]
        row = {field: '' for field in fields}
        row.update(source_path=name, output_path=name, integration_class=record['classification'],
                   status='SHIPPED', exact_path_rt56_collision='no', output_sha256=record['sha256'].upper(),
                   donor_sha256=source['sha256'].upper(), donor_source_sha256=source['sha256'].upper(),
                   donor_source_commit=lock()['source_commit'], donor_source_checkout='reviewed-working-tree-snapshot',
                   reason=reason.lstrip('; ') + '; source_snapshot=' + lock()['snapshot'] + '/' + source['snapshot'])
        chunks.append(encoded({field: row[field] for field in fields}))
    expected = b''.join(chunks)
    if previous not in (baseline, expected):
        raise ValueError('December scoped ledger refuses unrelated row changes')
    return expected


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group(required=True)
    modes.add_argument('--check', action='store_true')
    modes.add_argument('--apply-callback', action='store_true', help='Write only the checked great-power callback successor')
    modes.add_argument('--ledger-apply', action='store_true', help='Overlay only the sixteen reviewed runtime provenance rows')
    modes.add_argument('--ledger-check', action='store_true')
    args = parser.parse_args()
    try:
        verify_runtime(callback_predecessor=args.apply_callback)
        if args.apply_callback:
            (ROOT / CALLBACK).write_bytes(build_outputs()[CALLBACK])
            print('PASS December checked callback successor written')
        if args.ledger_apply or args.ledger_check:
            path = ROOT / lock()['ledger_path']
            #20261205_kpopmodder: Preserve the later scoped ledger when checking or explicitly replaying this ancestor.
            from upstream_ideological_update import historical_ledger_bytes, ledger_bytes as ideological_ledger
            current = historical_ledger_bytes(path.read_bytes())
            expected = ledger_bytes(current)
            if args.ledger_apply:
                path.write_bytes(ideological_ledger(expected))
            elif current != expected:
                raise ValueError('December scoped ledger is stale')
            print('PASS December scoped provenance: three updates and thirteen additions')
        print('PASS December update: 16 exact outputs; 15 homeland states; 9 bilingual keys; two fifty-submarine OOBs')
        print('RUNTIME NOT PROVEN: compatibility playset UI, actual effects, DLC branches, save/load and multiplayer.')
        return 0
    except (OSError, ValueError, KeyError, TypeError) as error:
        print('ERROR: ' + str(error), file=sys.stderr)
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
