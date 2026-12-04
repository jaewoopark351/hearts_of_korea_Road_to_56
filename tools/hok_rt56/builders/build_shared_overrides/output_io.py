#20261203_kpopmodder: Preserve build_shared_overrides output io in the legacy public namespace.
def apply(outputs: dict[Path, bytes]) -> None:
    #20261108_kpopmodder: Check every content-owned target before stale-file removal or any output write.
    from upstream_content_update import preflight_outputs
    preflight_outputs(outputs)
    for relative in STALE_WHOLE_FILES:
        path = COMPAT_ROOT / relative
        if path.exists():
            path.unlink()
            print(f"removed stale whole file: {relative}")
    for relative, expected in outputs.items():
        path = COMPAT_ROOT / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        if path.is_file() and path.read_bytes() == expected:
            print(f"unchanged: {relative}")
            continue
        path.write_bytes(expected)
        print(f"wrote: {relative}")


def check(outputs: dict[Path, bytes]) -> bool:
    ok = True
    for relative in STALE_WHOLE_FILES:
        if (COMPAT_ROOT / relative).exists():
            print(f"STALE: {relative}")
            ok = False
    for relative, expected in outputs.items():
        path = COMPAT_ROOT / relative
        if not path.is_file():
            print(f"MISSING: {relative}")
            ok = False
        elif path.read_bytes() != expected:
            print(f"MISMATCH: {relative}")
            ok = False
        else:
            print(f"OK: {relative}")
    return ok


