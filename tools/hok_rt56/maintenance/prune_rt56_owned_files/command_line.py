#20261203_kpopmodder: Preserve prune_rt56_owned_files command line in the legacy public namespace.
def main() -> int:
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--apply", action="store_true")
    mode.add_argument("--check", action="store_true")
    args = parser.parse_args()

    remaining = []
    for relative in RT56_OWNED:
        path = (ROOT / Path(relative)).resolve()
        path.relative_to(ROOT)
        if path.is_dir():
            raise RuntimeError(f"refusing to remove directory: {path}")
        if path.exists():
            remaining.append(relative)
            if args.apply:
                path.unlink()
                print(f"removed {relative}")
            else:
                print(f"present {relative}")
        else:
            print(f"absent  {relative}")
    if args.check and remaining:
        return 1
    return 0


