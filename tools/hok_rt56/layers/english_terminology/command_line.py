#20261203_kpopmodder: Preserve english_terminology command line in the legacy public namespace.
def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--check', action='store_true')
    mode.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    try:
        outputs = build_outputs()
        preflight_outputs(outputs)
        pending = [(ROOT / name, data) for name, data in outputs.items() if (ROOT / name).read_bytes() != data]
        if pending and not args.apply:
            raise ValueError('English terminology runtime mismatches: ' + ', '.join(p.relative_to(ROOT).as_posix() for p, _ in pending))
        for path, data in pending:
            path.write_bytes(data)
        print(f'PASS English terminology: 8 exact outputs, 43 translated values, {len(pending)} written; keys, tokens, Korean and historical inputs retained')
        return 0
    except (ValueError, KeyError, FileNotFoundError) as exc:
        print(f'ERROR: {exc}', file=sys.stderr)
        return 1


