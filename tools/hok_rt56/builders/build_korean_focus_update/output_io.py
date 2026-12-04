#20261203_kpopmodder: Preserve build_korean_focus_update output io in the legacy public namespace.
def apply(outputs: dict[Path, bytes]) -> None:
    preflight(outputs)
    verify_inputs()
    for relative, expected in outputs.items():
        destination = (REPO_ROOT / relative).resolve()
        destination.relative_to(REPO_ROOT)
        if destination.is_file() and destination.read_bytes() == expected:
            print(f"unchanged: {relative.as_posix()}")
            continue
        destination.parent.mkdir(parents=True, exist_ok=True)
        temporary = destination.with_name(destination.name + ".hok-focus.tmp")
        with temporary.open("xb") as handle:
            handle.write(expected)
        temporary.replace(destination)
        print(f"wrote: {relative.as_posix()}")


def check(outputs: dict[Path, bytes]) -> bool:
    ok = True
    for relative, expected in outputs.items():
        destination = REPO_ROOT / relative
        if not destination.is_file():
            print(f"MISSING: {relative.as_posix()}")
            ok = False
        elif destination.read_bytes() != expected:
            print(f"MISMATCH: {relative.as_posix()}")
            ok = False
        else:
            print(f"OK: {relative.as_posix()}")
    return ok


