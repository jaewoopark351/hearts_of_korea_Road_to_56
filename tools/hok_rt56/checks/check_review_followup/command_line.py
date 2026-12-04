#20261203_kpopmodder: Preserve check_review_followup command line in the legacy public namespace.
def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", required=True)
    parser.parse_args()
    try:
        verify_current()
        print("PASS review follow-up: four exact outputs; six guarded display fields; one bilingual key; one placement row removed; source checks only")
        return 0
    except (ValueError, OSError, UnicodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


