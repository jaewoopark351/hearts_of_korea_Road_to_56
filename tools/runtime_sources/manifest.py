#20261203_kpopmodder: Match the donor manifest API while validating RT56 ownership metadata separately from source bytes.
"""Read source declarations; retain output and fragment order verbatim."""

from __future__ import annotations

import json
from pathlib import Path
import re
from typing import NamedTuple

from .paths import checked_path, fragment_files, manifest_file, repository_root


class OutputSpec(NamedTuple):
    name: str
    path: Path
    parts: tuple[Path, ...]


def _unique_object(pairs):
    result = {}
    for name, value in pairs:
        if name in result:
            raise ValueError(f'Duplicate JSON field: {name}')
        result[name] = value
    return result


def _invalid_constant(value):
    raise ValueError(f'Non-finite JSON value: {value}')


def read_manifest(root, manifest_path=None):
    root = repository_root(root)
    location = manifest_file(root, manifest_path)
    manifest = json.loads(location.read_text(encoding='utf-8-sig'),
                          object_pairs_hook=_unique_object, parse_constant=_invalid_constant)
    if (not isinstance(manifest, dict) or type(manifest.get('version')) is not int
            or manifest.get('version') != 1 or not isinstance(manifest.get('outputs'), list)):
        raise ValueError('Unsupported runtime manifest schema')
    return manifest


def load_manifest(root, manifest_path=None):
    root = repository_root(root)
    manifest = read_manifest(root, manifest_path)
    seen_outputs, seen_parts, result = set(), set(), []
    for entry in manifest['outputs']:
        if not isinstance(entry, dict):
            raise ValueError('Each output must be an object')
        output = checked_path(root, entry.get('path'), source=False, _validated=True)
        name = str(output.resolve()).casefold()
        if name in seen_outputs:
            raise ValueError(f'Duplicate output: {entry["path"]}')
        seen_outputs.add(name)
        if (not isinstance(entry.get('responsibility'), str) or not entry['responsibility'].strip()
                or not isinstance(entry.get('parts'), list) or not entry['parts']):
            raise ValueError(f'Missing responsibility or fragments: {entry["path"]}')
        if 'owner' in entry and (not isinstance(entry['owner'], str) or not entry['owner'].strip()):
            raise ValueError(f'Invalid output owner: {entry["path"]}')
        if 'baseline_sha256' in entry and (
                not isinstance(entry['baseline_sha256'], str)
                or re.fullmatch(r'[0-9a-fA-F]{64}', entry['baseline_sha256']) is None):
            raise ValueError(f'Invalid baseline SHA-256: {entry["path"]}')
        if 'baseline_size' in entry and (type(entry['baseline_size']) is not int or entry['baseline_size'] < 0):
            raise ValueError(f'Invalid baseline size: {entry["path"]}')
        parts, output_parts = [], set()
        for part in entry['parts']:
            source = checked_path(root, part, source=True, _validated=True)
            key = part.casefold()
            if key in output_parts:
                raise ValueError(f'Fragment listed more than once in {entry["path"]}: {part}')
            if not source.is_file():
                raise ValueError(f'Source fragment is missing: {part}')
            output_parts.add(key)
            seen_parts.add(key)
            parts.append(source)
        result.append(OutputSpec(entry['path'], output, tuple(parts)))
    orphans = set(fragment_files(root)) - seen_parts
    if orphans:
        raise ValueError('Unlisted source fragments: ' + ', '.join(sorted(orphans)))
    return result, len(seen_parts)
