#20261203_kpopmodder: Preserve build_shared_overrides command line in the legacy public namespace.
def main() -> int:
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--apply", action="store_true")
    mode.add_argument("--check", action="store_true")
    args = parser.parse_args()
    outputs = build_outputs()
    if args.apply:
        apply(outputs)
        return 0
    return 0 if check(outputs) else 1


