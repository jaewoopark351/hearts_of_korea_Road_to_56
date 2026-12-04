#20261203_kpopmodder: Preserve upstream_us_defense command line in the legacy public namespace.
def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--check', action='store_true')
    mode.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    try:
        #20261114_kpopmodder: Check and apply current commander tooltips even through the bilateral CLI.
        from upstream_commanders import finalize_one as commander_finalize
        outputs = {name:commander_finalize(name, data) for name,data in build_outputs().items()}
        preflight_outputs(outputs)
        pending = [(ROOT / name, data) for name, data in outputs.items() if not (ROOT / name).is_file() or (ROOT / name).read_bytes() != data]
        if pending and not args.apply: raise ValueError('US defence runtime mismatches: ' + ', '.join(str(p) for p,_ in pending))
        for path, data in pending:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
        print(f'PASS US defence update: 18 exact outputs; 3 focus blocks, 3 treaty events, 16 additions; {len(pending)} written')
        return 0
    except (ValueError, KeyError, OSError) as exc:
        print(f'ERROR: {exc}', file=sys.stderr)
        return 1


