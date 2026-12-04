#20261203_kpopmodder: Preserve review_followup command line in the legacy public namespace.
def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--check', action='store_true')
    mode.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    try:
        #20261109_kpopmodder: This older CLI must preserve the separately reviewed terminal English output.
        outputs = finalize_outputs(build_outputs())
        preflight_outputs(outputs)
        pending = [(ROOT / name, data) for name, data in outputs.items() if (ROOT / name).read_bytes() != data]
        if pending and not args.apply:
            raise ValueError('follow-up runtime mismatches: ' + ', '.join(p.relative_to(ROOT).as_posix() for p, _ in pending))
        for path, data in pending:
            path.write_bytes(data)
        print(f'PASS review follow-up: {len(outputs)} exact registered outputs; {len(pending)} written; source/host pins retained')
        return 0
    except (ValueError, KeyError, FileNotFoundError) as exc:
        print(f'ERROR: {exc}', file=sys.stderr)
        return 1


