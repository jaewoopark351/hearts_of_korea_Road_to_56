#20261203_kpopmodder: Retain the donor path API and reject Windows aliases before any source or output access.
"""Validate build paths; no file content or manifest schema handling."""

from __future__ import annotations

import os
from pathlib import Path, PurePosixPath
import stat


RUNTIME_ROOTS = frozenset(('common', 'events', 'history', 'interface', 'localisation',
                           'map', 'gfx', 'portraits', 'music', 'sound'))
RUNTIME_SUFFIXES = frozenset(('.txt', '.yml', '.gfx', '.gui', '.asset', '.csv', '.lua'))
_DEVICE_NAMES = frozenset({'con', 'prn', 'aux', 'nul'} | {
    prefix + str(number) for prefix in ('com', 'lpt') for number in range(1, 10)
})


def _reject_link(path):
    try:
        information = path.lstat()
    except FileNotFoundError:
        return
    if (stat.S_ISLNK(information.st_mode)
            or getattr(information, 'st_file_attributes', 0)
            & getattr(stat, 'FILE_ATTRIBUTE_REPARSE_POINT', 0x400)
            or getattr(path, 'is_junction', lambda: False)()):
        raise ValueError(f'Links and reparse points are not allowed: {path}')


def repository_root(value):
    root = Path(os.path.abspath(value))
    for cursor in (root, *root.parents):
        _reject_link(cursor)
    if not root.is_dir():
        raise ValueError(f'Repository root is not a directory: {root}')
    return root.resolve(strict=True)


def relative_path(value):
    if (not isinstance(value, str) or not value or '\\' in value
            or any(ord(character) < 32 or ord(character) == 127 for character in value)):
        raise ValueError(f'Expected a relative POSIX path: {value!r}')
    relative = PurePosixPath(value)
    if (relative.is_absolute() or not relative.parts or relative.as_posix() != value
            or any(part in ('.', '..') or ':' in part or part.endswith(('.', ' '))
                   or part.split('.', 1)[0].casefold() in _DEVICE_NAMES
                   for part in relative.parts)):
        raise ValueError(f'Unsafe path: {value!r}')
    return relative


def checked_path(root, value, *, source, _validated=False):
    root = root if _validated else repository_root(root)
    relative = relative_path(value)
    if source:
        if relative.parts[:2] != ('src', 'runtime') or relative.suffix != '.part':
            raise ValueError(f'Fragment must be under src/runtime/ and end in .part: {value}')
    elif relative.parts[0] not in RUNTIME_ROOTS or relative.suffix not in RUNTIME_SUFFIXES:
        raise ValueError(f'Output is not an allowed runtime text file: {value}')
    path = root.joinpath(*relative.parts)
    cursor = path
    while True:
        _reject_link(cursor)
        if cursor == root:
            break
        if cursor != path and cursor.exists() and not cursor.is_dir():
            raise ValueError(f'Path parent is not a directory: {cursor}')
        cursor = cursor.parent
    if not path.resolve().is_relative_to(root):
        raise ValueError(f'Path escapes the repository: {value!r}')
    if path.exists() and not path.is_file():
        raise ValueError(f'Expected a file path: {value}')
    return path


def manifest_file(root, manifest_path=None):
    candidate = root / 'src/runtime_manifest.json' if manifest_path is None else Path(manifest_path)
    if not candidate.is_absolute():
        candidate = root / candidate
    try:
        name = candidate.relative_to(root).as_posix()
    except ValueError as error:
        raise ValueError('Runtime manifest must be inside the repository') from error
    relative = relative_path(name)
    path = root.joinpath(*relative.parts)
    cursor = path
    while True:
        _reject_link(cursor)
        if cursor == root:
            break
        cursor = cursor.parent
    if not path.is_file():
        raise ValueError(f'Runtime manifest is missing or is not a file: {name}')
    return path


def fragment_files(root):
    source_root = root / 'src/runtime'
    for cursor in (root / 'src', source_root):
        _reject_link(cursor)
        if cursor.exists() and not cursor.is_dir():
            raise ValueError(f'Source root is not a directory: {cursor}')
    result = {}
    pending = [source_root] if source_root.exists() else []
    while pending:
        directory = pending.pop()
        for child in directory.iterdir():
            _reject_link(child)
            if child.is_dir():
                pending.append(child)
            elif child.suffix.casefold() == '.part':
                name = child.relative_to(root).as_posix()
                relative = relative_path(name)
                if relative.suffix != '.part':
                    raise ValueError(f'Fragment must end in .part: {name}')
                key = name.casefold()
                if key in result:
                    raise ValueError(f'Case-colliding source fragments: {name}')
                result[key] = child
    return result
