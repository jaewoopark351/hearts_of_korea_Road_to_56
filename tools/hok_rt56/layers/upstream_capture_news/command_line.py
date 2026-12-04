#20261203_kpopmodder: Preserve upstream_capture_news command line in the legacy public namespace.
def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--apply', action='store_true')
    mode.add_argument('--check', action='store_true')
    args = parser.parse_args()
    try:
        outputs = build_outputs()
        preflight_outputs(outputs)
        pending = [(ROOT / name, data) for name, data in outputs.items() if (ROOT / name).read_bytes() != data]
        if pending and not args.apply: raise ValueError('capture-news runtime differs from reviewed output')
        for path, data in pending: path.write_bytes(data)
        print(f'PASS capture-news update: 3 trigger blocks; 1 output; {len(pending)} written')
        return 0
    except (ValueError, KeyError, OSError) as exc:
        print(f'ERROR: {exc}', file=sys.stderr)
        return 1


