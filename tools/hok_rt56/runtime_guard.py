#20261203_kpopmodder: Refuse legacy runtime writes that could ignore or overwrite the current editable fragments.
"""Explicit legacy mutation guards; never replace pathlib or project file reads."""

from contextvars import ContextVar
from functools import wraps
import hashlib
from pathlib import Path
import sys

from runtime_sources.assembler import assemble
from runtime_sources.manifest import read_manifest


_ACTIVE_ROOTS = ContextVar('hok_runtime_guard_active_roots', default=())
_DIRECT_MUTATIONS = {
    'build_east_asia_overrides': ('write_if_changed',),
    'build_korean_assets': ('apply',),
    'build_korean_focus_update': ('apply',),
    'build_rt56_map': ('write_if_changed',),
    'build_shared_overrides': ('apply',),
    'migrate_doctrines': ('apply',),
}
_WRITER_MODULES = frozenset({
    *_DIRECT_MUTATIONS, 'build_integration_manifest', 'english_terminology',
    'korean_equipment_localisation', 'korean_state_split', 'migrate_hok_ids',
    'prune_non_korean_content', 'prune_rt56_owned_files', 'review_followup',
    'rt56_host_update', 'upstream_capture_news', 'upstream_commanders',
    'upstream_content_update', 'upstream_democratic_support', 'upstream_industry_update',
    'upstream_scientists', 'upstream_us_defense',
})


def _names(values, root):
    if values is None:
        return None
    result = set()
    for value in values:
        path = Path(value)
        if not path.is_absolute():
            path = root / path
        result.add(str(path.resolve()).casefold())
    return result


def require_legacy_baseline(root, names=None):
    """Before an old writer runs, require affected disk/source bytes to be its baseline.

    Historical generators still verify their original inputs and outputs themselves.
    Editable changes are written by build_runtime; replaying an upstream transition
    after those edits requires an explicit merge, rather than silently discarding them.
    """
    root = Path(root)
    selected = _names(names, root)
    metadata = read_manifest(root)
    records = {record['path'].casefold(): record for record in metadata['outputs']}
    outputs, _ = assemble(root, root / 'src/runtime_manifest.json')
    errors = []
    for name, path, payload in outputs:
        if selected is not None and str(path.resolve()).casefold() not in selected:
            continue
        record = records[name.casefold()]
        baseline = record.get('baseline_sha256')
        size = record.get('baseline_size')
        if not isinstance(baseline, str) or type(size) is not int:
            errors.append(name + ': no reviewed legacy baseline')
            continue
        if len(payload) != size or hashlib.sha256(payload).hexdigest().lower() != baseline.lower():
            errors.append(name + ': editable fragments differ from the legacy baseline')
        elif not path.is_file() or path.read_bytes() != payload:
            errors.append(name + ': current output differs from its editable fragments')
    if errors:
        raise RuntimeError(
            'Legacy runtime write refused; use python -B tools/build_runtime.py --write '
            'for fragment edits, or review an explicit upstream/source transition first.\n'
            + '\n'.join(errors)
        )


def _is_write_command(module):
    arguments = sys.argv[1:]
    if '--help' in arguments or '-h' in arguments:
        return False
    if module == 'build_integration_manifest' and (
            '--documentation-only' in arguments or '--refactor-only' in arguments):
        return False
    if module == 'build_korean_focus_update':
        return '--check' not in arguments
    return '--apply' in arguments


def _guard_function(function, root, module, name):
    @wraps(function)
    def guarded(*arguments, **keywords):
        if name == 'main' and not _is_write_command(module):
            return function(*arguments, **keywords)
        if name == 'write_if_changed':
            writing = arguments[2] if len(arguments) > 2 else keywords.get('apply', False)
            if not writing:
                return function(*arguments, **keywords)
            affected = (arguments[0],) if arguments else (keywords['relative'],)
        elif name == 'apply':
            affected = arguments[0] if arguments else keywords.get('outputs')
        else:
            # Batch commands establish their output sets internally. Guard all
            # registered sources once before allowing the original batch to run.
            affected = None
        key = str(root)
        active = _ACTIVE_ROOTS.get()
        if key in active:
            return function(*arguments, **keywords)
        try:
            require_legacy_baseline(root, affected)
        except (OSError, RuntimeError, ValueError, KeyError, TypeError) as error:
            if name != 'main':
                raise
            print('ERROR: ' + str(error), file=sys.stderr)
            return 2
        token = _ACTIVE_ROOTS.set((*active, key))
        try:
            return function(*arguments, **keywords)
        finally:
            _ACTIVE_ROOTS.reset(token)
    return guarded


def install(namespace):
    """Wrap only explicit legacy mutation APIs; leave reads, checks and Path intact."""
    location = Path(namespace['__file__'])
    module = location.stem
    if module not in _WRITER_MODULES:
        return
    root = location.resolve().parents[1]
    names = (*_DIRECT_MUTATIONS.get(module, ()), 'main')
    for name in names:
        function = namespace.get(name)
        if callable(function):
            namespace[name] = _guard_function(function, root, module, name)
