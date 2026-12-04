#20261203_kpopmodder: Preserve build_east_asia_overrides command line in the legacy public namespace.
def main() -> int:
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--apply", action="store_true")
    mode.add_argument("--check", action="store_true")
    args = parser.parse_args()
    try:
        verify_inputs()
        outputs = build_all()
        if args.apply:
            _preflight_content_outputs(outputs)
        messages = [write_if_changed(path, data, args.apply) for path, data in sorted(outputs.items())]
        if args.check and any(message.startswith("would-write") for message in messages):
            print("Generated-output mismatches:", file=sys.stderr)
            print("\n".join(message for message in messages if message.startswith("would-write")), file=sys.stderr)
            return 1
        print("\n".join(messages))
        print(f"east-asia-overrides {len(outputs)}; korea-states {len(ALL_KOREA)}; tsushima-state 1147")
        return 0
    except BuildError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2


