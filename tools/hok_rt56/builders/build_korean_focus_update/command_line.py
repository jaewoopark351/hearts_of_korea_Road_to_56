#20261203_kpopmodder: Preserve build_korean_focus_update command line in the legacy public namespace.
def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare without writing outputs")
    args = parser.parse_args()
    try:
        outputs = build_all()
        if args.check:
            return 0 if check(outputs) else 1
        apply(outputs)
        return 0
    except (OSError, RuntimeError, ValueError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 2


