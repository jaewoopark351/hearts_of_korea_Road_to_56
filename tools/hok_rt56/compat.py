#20261203_kpopmodder: Compose explicit responsibility sources into preserved public module namespaces.
"""Compatibility composition for legacy CLI/import, globals and __file__ contracts.

Responsibility sources are valid Python composition units, not independent imports.
Each facade explicitly orders its units; no directory scan controls execution.
"""
import __future__
from pathlib import Path
import re

_PACKAGE_ROOT = Path(__file__).resolve().parent
_SOURCE_NAME = re.compile(r"(?:sources|builders|layers|checks|ledger|maintenance)/[a-z][a-z0-9_]*/[a-z][a-z0-9_]*\.py\Z")
_FUTURE_MASK = 0
for _feature_name in __future__.all_feature_names:
    _FUTURE_MASK |= getattr(__future__, _feature_name).compiler_flag


def _install_runtime_owner(namespace):
    """Require explicit mutation guards after all legacy definitions exist."""
    from hok_rt56.runtime_guard import install
    install(namespace)


def load_sections(namespace, sections):
    """Preserve globals/annotations, source order and original facade __file__."""
    original_file = namespace['__file__']
    if len(set(sections)) != len(sections):
        raise ValueError('Duplicate responsibility source')
    paths = []
    for name in sections:
        if not isinstance(name, str) or not _SOURCE_NAME.fullmatch(name):
            raise ValueError(f'Invalid responsibility source name: {name!r}')
        path = _PACKAGE_ROOT / name
        if path.resolve() != path or not path.resolve().is_relative_to(_PACKAGE_ROOT):
            raise ValueError(f'Unexpected responsibility source target: {name}')
        paths.append(path)
    # Read all sources first: a missing unit must not execute a partial module.
    sources = [(path, path.read_bytes()) for path in paths]
    flags = 0
    codes = []
    for path, payload in sources:
        code = compile(payload, str(path), 'exec', flags=flags, dont_inherit=True)
        flags |= code.co_flags & _FUTURE_MASK
        codes.append(code)
    for code in codes:
        exec(code, namespace)
        if namespace['__file__'] != original_file:
            raise ValueError('Responsibility source changed the public module __file__')
    _install_runtime_owner(namespace)
