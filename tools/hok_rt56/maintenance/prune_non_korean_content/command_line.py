#20261203_kpopmodder: Preserve prune_non_korean_content command line in the legacy public namespace.
def main() -> int:
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--apply", action="store_true")
    mode.add_argument("--check", action="store_true")
    args = parser.parse_args()

    generated = outputs()
    #20261114_kpopmodder: Protect the exact paired setup descriptions before an inherited pruning writer runs.
    from upstream_commanders import preflight_outputs as commander_preflight
    commander_preflight(generated)
    #20261112_kpopmodder: Protect the terminal city-news revision before the historical pruning writer runs.
    from upstream_capture_news import preflight_outputs as capture_preflight
    capture_preflight(generated)
    #20261109_kpopmodder: Refuse independent changes to the protected English output before any pruning writer runs.
    from english_terminology import preflight_outputs as terminology_preflight
    terminology_preflight(generated)
    mismatches = False
    for relative, expected in generated.items():
        path = safe_path(relative)
        current = path.read_bytes() if path.is_file() else None
        if current == expected:
            print(f"unchanged {relative} {sha256(expected)}")
        elif args.apply:
            temporary = path.with_name(path.name + ".hok-korea-only.tmp")
            temporary.write_bytes(expected)
            temporary.replace(path)
            print(f"written   {relative} {sha256(expected)}")
        else:
            print(f"mismatch  {relative}")
            mismatches = True

    for relative in REMOVE_FILES:
        path = safe_path(relative)
        if path.is_dir():
            raise PruneError(f"refusing to remove a directory: {path}")
        if path.exists() and args.apply:
            path.unlink()
            print(f"removed   {relative}")
        elif path.exists():
            print(f"present   {relative}")
            mismatches = True
        else:
            print(f"absent    {relative}")
    return 1 if mismatches else 0


