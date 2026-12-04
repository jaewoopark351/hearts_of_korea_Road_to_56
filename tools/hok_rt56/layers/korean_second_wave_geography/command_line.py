#20261203_kpopmodder: Preserve korean_second_wave_geography command line in the legacy public namespace.
def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify geography evidence and bounded transformation contracts")
    parser.parse_args()
    verify_geography_inputs()
    run_self_checks()
    print("PASS: ADR-0005 geography pins and transformation contracts")
    return 0


