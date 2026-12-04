#20261203_kpopmodder: Preserve build_rt56_map command line in the legacy public namespace.
def main() -> int:
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--apply", action="store_true", help="write generated files under the repository")
    mode.add_argument("--check", action="store_true", help="verify that repository files match generated output")
    #20261011_kpopmodder: Offer bounded placement generation while preserving the full source-drift gate.
    parser.add_argument("--buildings-only", action="store_true", help="generate/check buildings only; require 23 unchanged final companion outputs")
    args = parser.parse_args()

    try:
        verify_inputs(buildings_only=args.buildings_only)
        outputs, pixel_counts, overlay_pixels = build_all(buildings_only=args.buildings_only)
        verify_inputs(buildings_only=args.buildings_only)
        messages = [write_if_changed(path, data, args.apply) for path, data in sorted(outputs.items())]
        if args.check:
            mismatches = [message for message in messages if message.startswith("would-write")]
            if mismatches:
                print("Generated-output mismatches:", file=sys.stderr)
                print("\n".join(mismatches), file=sys.stderr)
                return 1
        print("\n".join(messages))
        print(
            f"overlay-pixels {overlay_pixels}; custom-province-pixels {sum(pixel_counts.values())}; "
            f"new-provinces {len(pixel_counts)}; new-states 4; reused-RT56-states 4"
        )
        return 0
    except BuildError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2


