#20261203_kpopmodder: Preserve upstream_industry_update command line in the legacy public namespace.
def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--check', action='store_true')
    mode.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    try:
        from upstream_us_defense import finalize_one as defense_finalize
        outputs = {name:defense_finalize(name,data) for name,data in current_outputs().items()}
        preflight_outputs(outputs)
        pending = [(ROOT / name, data) for name, data in outputs.items() if (ROOT / name).read_bytes() != data]
        if pending and not args.apply: raise ValueError('industry runtime mismatches: ' + ', '.join(str(p) for p,_ in pending))
        for path, data in pending: path.write_bytes(data)
        print(f'PASS industry/fission updates: 4 exact outputs; preserved industry delta plus one 150% nuclear research bonus; {len(pending)} written')
        return 0
    except (ValueError, KeyError, FileNotFoundError) as exc:
        print(f'ERROR: {exc}', file=sys.stderr)
        return 1


