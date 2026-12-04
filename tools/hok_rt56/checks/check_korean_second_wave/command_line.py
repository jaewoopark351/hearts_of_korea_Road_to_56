#20261203_kpopmodder: Preserve check_korean_second_wave command line in the legacy public namespace.
def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--self-test", action="store_true")
    mode.add_argument("--royal-self-test", action="store_true")
    mode.add_argument("--civic-self-test", action="store_true")
    mode.add_argument("--civic-check", action="store_true")
    mode.add_argument("--shipbuilding-check", action="store_true")
    mode.add_argument("--shipbuilding-self-test", action="store_true")
    mode.add_argument("--feature-check", action="store_true")
    mode.add_argument("--democratic-layout-check", action="store_true")
    args = parser.parse_args()
    try:
        run_democratic_layout_checks() if args.democratic_layout_check else run_feature_checks() if args.feature_check else run_shipbuilding_checks() if args.shipbuilding_check else run_shipbuilding_self_tests() if args.shipbuilding_self_test else run_civic_checks() if args.civic_check else run_civic_self_tests() if args.civic_self_test else run_royal_self_tests() if args.royal_self_test else run_self_tests() if args.self_test else run_checks()
    except (OSError, UnicodeError, ValueError, KeyError, StopIteration) as exc:
        print(f"ERROR Korean second-wave contract: {exc}")
        return 1
    return 0


