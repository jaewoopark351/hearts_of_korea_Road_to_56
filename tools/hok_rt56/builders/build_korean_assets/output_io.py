#20261203_kpopmodder: Preserve build_korean_assets output io in the legacy public namespace.
def apply(outputs: dict[Path, bytes]) -> None:
    preflight(outputs)
    for relative, expected in outputs.items():
        destination = (ROOT / relative).resolve()
        destination.relative_to(ROOT)
        if destination.is_file() and destination.read_bytes() == expected:
            print(f"unchanged: {relative.as_posix()}")
            continue
        destination.parent.mkdir(parents=True, exist_ok=True)
        temporary = destination.with_name(destination.name + ".hok-asset.tmp")
        temporary.write_bytes(expected)
        temporary.replace(destination)
        print(f"wrote: {relative.as_posix()}")


def check(outputs: dict[Path, bytes]) -> bool:
    ok = True
    legacy = ROOT / DONOR_VOICE_REGISTRY
    if legacy.exists():
        print(f"UNEXPECTED: {DONOR_VOICE_REGISTRY.as_posix()}")
        ok = False
    for relative, expected in outputs.items():
        destination = ROOT / relative
        if not destination.is_file():
            print(f"MISSING: {relative.as_posix()}")
            ok = False
        elif destination.read_bytes() != expected:
            print(f"MISMATCH: {relative.as_posix()}")
            ok = False
        else:
            print(f"OK: {relative.as_posix()}")
    return ok


