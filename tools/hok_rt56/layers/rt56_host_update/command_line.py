#20261203_kpopmodder: Preserve rt56_host_update command line in the legacy public namespace.
def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--check', action='store_true')
    mode.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    try:
        verify_inputs()
        outputs = build_outputs()
        preflight_outputs(outputs)
        pending = [(ROOT / name, data) for name, data in outputs.items() if (ROOT / name).read_bytes() != data]
        if pending and args.check:
            raise ValueError('host transition runtime mismatch: ' + ', '.join(str(p.relative_to(ROOT)) for p, _ in pending))
        verify_inputs()
        for path, data in pending:
            path.write_bytes(data)
        print('PASS RT56 host transition: four pinned merges; Korean content32 and map24 retained')
        return 0
    except (ValueError, KeyError, OSError) as exc:
        print(f'ERROR: {exc}', file=sys.stderr)
        return 1


