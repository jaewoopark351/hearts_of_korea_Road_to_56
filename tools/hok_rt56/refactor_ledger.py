#20261203_kpopmodder: Record reviewed native-file splits without changing source provenance or unrelated ledger rows.
"""Explicit native transitions for the integration ledger, not project read projection."""

import csv
import hashlib
import io
import json
from pathlib import Path

from runtime_sources.paths import checked_path, repository_root


CONFIG = 'docs/data/HOK_RT56_NATIVE_SOURCE_TRANSITIONS.json'
_REASON = ' | refactor-native=2026-12-03; '


def _digest(payload):
    return hashlib.sha256(payload).hexdigest().upper()


def load_transitions(root):
    root = repository_root(root)
    location = root / CONFIG
    if location.is_symlink() or getattr(location, 'is_junction', lambda: False)():
        raise ValueError('Native transition configuration must not be a link')
    config = json.loads(location.read_text(encoding='utf-8-sig'))
    if (not isinstance(config, dict) or type(config.get('version')) is not int
            or config['version'] != 1 or not isinstance(config.get('transitions'), list)):
        raise ValueError('Unsupported native transition schema')
    seen, outputs, result = set(), set(), {}
    for transition in config['transitions']:
        if not isinstance(transition, dict):
            raise ValueError('Each native transition must be an object')
        original = transition.get('original_path')
        checked_path(root, original, source=False)
        key = original.casefold()
        if key in seen:
            raise ValueError('Duplicate native transition: ' + original)
        seen.add(key)
        if (not isinstance(transition.get('outputs'), list) or not transition['outputs']
                or not isinstance(transition.get('reconstruction_slices'), list)
                or not transition['reconstruction_slices']):
            raise ValueError('Missing native transition outputs/slices: ' + original)
        declared = set()
        for output in transition['outputs']:
            path = checked_path(root, output['path'], source=False)
            name = output['path'].casefold()
            if name in outputs:
                raise ValueError('Duplicate native output: ' + output['path'])
            outputs.add(name)
            declared.add(name)
            #20261211_kpopmodder: Verify native split baselines underneath only the exact continuation-art successor.
            from upstream_continuation_icons import historical_bytes as icon_historical
            payload = icon_historical(output['path'], path.read_bytes())
            if (_digest(payload) != str(output.get('sha256', '')).upper()
                    or type(output.get('size')) is not int or len(payload) != output['size']):
                raise ValueError('Native output drift: ' + output['path'])
        if original.casefold() not in declared:
            raise ValueError('Native split must retain its original runtime path: ' + original)
        chunks = []
        for item in transition['reconstruction_slices']:
            if item.get('path', '').casefold() not in declared:
                raise ValueError('Native reconstruction refers to an undeclared output: ' + original)
            payload = icon_historical(item['path'], checked_path(root, item['path'], source=False).read_bytes())
            start, end = item.get('start'), item.get('end')
            if type(start) is not int or type(end) is not int or not 0 <= start <= end <= len(payload):
                raise ValueError('Invalid native reconstruction slice: ' + original)
            chunks.append(payload[start:end])
        baseline = b''.join(chunks)
        if (type(transition.get('baseline_size')) is not int
                or len(baseline) != transition['baseline_size']
                or _digest(baseline) != str(transition.get('baseline_sha256', '')).upper()):
            raise ValueError('Native baseline reconstruction drift: ' + original)
        result[original] = (transition, baseline)
    return result


def historical_output_bytes(root, relative, current):
    """Reconstruct only an explicitly reviewed native original for old ledger hashes."""
    name = str(relative).replace('\\', '/')
    config = json.loads((Path(root) / CONFIG).read_text(encoding='utf-8-sig'))
    if name not in {record['original_path'] for record in config['transitions']}:
        return current
    transition = load_transitions(root).get(name)
    return transition[1] if transition is not None else current


def _rows(data):
    text = data.decode('utf-8')
    lines = text.splitlines(keepends=True)
    reader = csv.reader(iter(lines))
    fields = next(reader)
    end = reader.line_num
    header = ''.join(lines[:end]).encode('utf-8')
    rows = []
    for values in reader:
        if len(values) != len(fields):
            raise ValueError('Native ledger update requires a rectangular CSV')
        raw = ''.join(lines[end:reader.line_num]).encode('utf-8')
        rows.append((dict(zip(fields, values)), raw))
        end = reader.line_num
    return fields, header, rows


def ledger_bytes(root, data):
    """Update output mapping/hash/reason for reviewed splits; preserve every other cell."""
    transitions = load_transitions(root)
    fields, header, rows = _rows(data)
    required = {'source_path', 'output_path', 'output_sha256', 'reason'}
    if not required.issubset(fields):
        raise ValueError('Native ledger update requires the integration schema')
    updated = {}
    for original, (transition, _) in transitions.items():
        matches = [(index, row) for index, (row, _) in enumerate(rows)
                   if row['source_path'] == original]
        if len(matches) != 1:
            raise ValueError('Native transition must have exactly one source ledger row: ' + original)
        index, old = matches[0]
        paths = ' | '.join(output['path'] for output in transition['outputs'])
        hashes = ' | '.join(output['path'] + '=' + output['sha256'].upper()
                            for output in transition['outputs'])
        original_row = (old['output_path'] == original
                        and old['output_sha256'].upper() == transition['baseline_sha256'].upper())
        mapped_row = old['output_path'] == paths and old['output_sha256'] == hashes
        if not (original_row or mapped_row):
            raise ValueError('Native ledger lost its reviewed predecessor: ' + original)
        row = dict(old)
        row['output_path'] = paths
        row['output_sha256'] = hashes
        row['reason'] = old['reason'].split(_REASON, 1)[0] + _REASON + 'transition=' + CONFIG
        if any(row[field] != old[field] for field in fields
               if field not in {'output_path', 'output_sha256', 'reason'}):
            raise ValueError('Native ledger changed source provenance: ' + original)
        updated[index] = row
    chunks = [header]
    for index, (old, raw) in enumerate(rows):
        row = updated.get(index, old)
        if row == old:
            chunks.append(raw)
        else:
            stream = io.StringIO(newline='')
            writer = csv.DictWriter(stream, fieldnames=fields, lineterminator='\n')
            writer.writerow(row)
            chunks.append(stream.getvalue().encode('utf-8'))
    return b''.join(chunks)
