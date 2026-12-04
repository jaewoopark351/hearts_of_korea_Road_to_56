#20261203_kpopmodder: Preserve upstream_commanders command line in the legacy public namespace.
def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--apply', action='store_true')
    mode.add_argument('--check', action='store_true')
    args = parser.parse_args()
    try:
        #20261120_kpopmodder: Check the current democratic successor when the historical commander owner runs directly.
        from upstream_democratic_support import finalize_one as democratic_finalize
        outputs = {name:democratic_finalize(name,data) for name,data in build_outputs().items()}
        preflight_outputs(outputs)
        pending = [(ROOT/name,data) for name,data in outputs.items() if (ROOT/name).read_bytes() != data]
        if pending and not args.apply: raise ValueError('commander runtime differs from reviewed output')
        for path,data in pending: path.write_bytes(data)
        print(f'PASS commander unlock: 3 military roles; 5 exact outputs; {len(pending)} written')
        return 0
    except (ValueError, KeyError, OSError) as exc:
        print(f'ERROR: {exc}', file=sys.stderr)
        return 1


