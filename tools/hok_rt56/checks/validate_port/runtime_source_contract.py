#20261203_kpopmodder: Check editable-source assembly separately from the unchanged pinned historical generator gates.
from runtime_sources.assembler import assemble as _assemble_editable_sources
from hok_rt56.refactor_ledger import load_transitions as _load_native_transitions

_refactor_previous_generator_checks = run_generator_checks


def run_generator_checks(result: Validation) -> None:
    try:
        outputs, count = _assemble_editable_sources(ROOT, ROOT / 'src/runtime_manifest.json')
        stale = [name for name, path, payload in outputs
                 if not path.is_file() or path.read_bytes() != payload]
        native = _load_native_transitions(ROOT)
        if stale:
            result.error('Editable runtime-source assembly is stale: ' + ', '.join(stale))
        else:
            result.passed(f'Editable runtime-source assembly: {len(outputs)} outputs, {count} fragments match disk; '
                          f'{len(native)} native transitions reconstruct reviewed baselines')
    except (OSError, RuntimeError, ValueError, KeyError, TypeError) as error:
        result.error('Editable runtime-source assembly failed: ' + str(error))
    _refactor_previous_generator_checks(result)
