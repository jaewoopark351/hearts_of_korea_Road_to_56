#20261203_kpopmodder: Preserve upstream_scientists command line in the legacy public namespace.
def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    try:
        outputs = build_outputs()
        preflight_outputs(outputs)
        pending = [(ROOT / name, data) for name, data in outputs.items()
                   if not (ROOT / name).is_file() or (ROOT / name).read_bytes() != data]
        if pending and not args.apply:
            raise ValueError("scientist runtime mismatches: " + ", ".join(str(path.relative_to(ROOT)) for path, _ in pending))
        for path, data in pending:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
        print(f"PASS Korean recruitment update: 20 exact outputs; 16 portraits; KOR names 56/11/14; {len(pending)} written")
        return 0
    except (ValueError, KeyError, OSError, UnicodeError, struct.error) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


