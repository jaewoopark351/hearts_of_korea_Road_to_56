#20261203_kpopmodder: Overlay reviewed native-file mappings after unchanged historical provenance layers.
from hok_rt56.refactor_ledger import historical_output_bytes as _refactor_historical_bytes
from hok_rt56.refactor_ledger import ledger_bytes as _refactor_ledger_bytes

_refactor_previous_historical_output_bytes = historical_output_bytes
_refactor_previous_build_csv = build_csv
_refactor_previous_build_state_split_csv = build_state_split_csv
_refactor_previous_build_prospecting_csv = build_prospecting_csv
_refactor_previous_main = main


def historical_output_bytes(relative: str) -> bytes:
    current = (REPO_ROOT / relative).read_bytes()
    reconstructed = _refactor_historical_bytes(REPO_ROOT, relative, current)
    if reconstructed == current:
        return _refactor_previous_historical_output_bytes(relative)
    return remove_english_translation(relative, pre_shipbuilding_bytes(relative, reconstructed))


def build_csv():
    payload, counts, collisions = _refactor_previous_build_csv()
    #20261205_kpopmodder: Append the exact December provenance after every unchanged historical/native ledger layer.
    from upstream_december_update import ledger_bytes as december_ledger_bytes
    #20261205_kpopmodder: Append only the checked ideological successor rows after the preserved December ledger.
    from upstream_ideological_update import ledger_bytes as ideological_ledger_bytes
    return ideological_ledger_bytes(december_ledger_bytes(_refactor_ledger_bytes(REPO_ROOT, payload))), counts, collisions


def build_state_split_csv():
    #20261205_kpopmodder: Keep scoped historical regeneration on the same reviewed December successor rows.
    from upstream_december_update import ledger_bytes as december_ledger_bytes
    #20261205_kpopmodder: Keep the same exact terminal ideological provenance in scoped historical regeneration.
    from upstream_ideological_update import ledger_bytes as ideological_ledger_bytes
    return ideological_ledger_bytes(december_ledger_bytes(_refactor_ledger_bytes(REPO_ROOT, _refactor_previous_build_state_split_csv())))


def build_prospecting_csv():
    #20261205_kpopmodder: Preserve December additions when the existing prospecting provenance is regenerated.
    from upstream_december_update import ledger_bytes as december_ledger_bytes
    #20261205_kpopmodder: Preserve ideological additions when the older prospecting ledger is replayed.
    from upstream_ideological_update import ledger_bytes as ideological_ledger_bytes
    return ideological_ledger_bytes(december_ledger_bytes(_refactor_ledger_bytes(REPO_ROOT, _refactor_previous_build_prospecting_csv())))


def build_refactor_csv():
    #20261211_kpopmodder: Preserve the exact icon successor when the scoped native provenance check reconstructs its old baseline.
    from upstream_continuation_icons import historical_ledger_bytes as icon_historical_ledger, ledger_bytes as icon_ledger
    return icon_ledger(_refactor_ledger_bytes(REPO_ROOT, icon_historical_ledger(OUTPUT.read_bytes())))


def main() -> int:
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--apply', action='store_true')
    mode.add_argument('--check', action='store_true')
    scope = parser.add_mutually_exclusive_group()
    scope.add_argument('--documentation-only', action='store_true',
                       help='Refresh/check only AGENTS.md output_sha256; other rows are retained without validation')
    scope.add_argument('--resource-prospecting-only', action='store_true',
                       help='Refresh/check only the Korean prospecting and Sinarirang rows')
    scope.add_argument('--state-split-only', action='store_true',
                       help='Replay only the pinned Korean state-split rows over the frozen pre-split ledger')
    scope.add_argument('--refactor-only', action='store_true',
                       help='Refresh/check only reviewed native split output mappings; preserve other rows')
    arguments = parser.parse_args()
    if not arguments.refactor_only:
        return _refactor_previous_main()
    try:
        expected = build_refactor_csv()
        if OUTPUT.read_bytes() == expected:
            print(f'unchanged {OUTPUT.relative_to(REPO_ROOT).as_posix()} {sha256(OUTPUT)}')
        elif arguments.apply:
            temporary = OUTPUT.with_name(OUTPUT.name + '.tmp')
            if temporary.exists():
                raise RuntimeError('Refusing to overwrite an existing ledger temporary file')
            temporary.write_bytes(expected)
            temporary.replace(OUTPUT)
            print(f'written   {OUTPUT.relative_to(REPO_ROOT).as_posix()} {sha256(OUTPUT)}')
        else:
            print(f'mismatch  {OUTPUT.relative_to(REPO_ROOT).as_posix()}')
            return 1
        print('refactor-only: reviewed native output mappings; other rows retained without validation')
        return 0
    except (OSError, RuntimeError, ValueError, KeyError, TypeError) as error:
        print('ERROR: ' + str(error), file=sys.stderr)
        return 2
