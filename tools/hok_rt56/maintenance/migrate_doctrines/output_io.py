#20261203_kpopmodder: Preserve migrate_doctrines output io in the legacy public namespace.
def apply(outputs: dict[Path, bytes]) -> None:
    for relative, expected in outputs.items():
        destination = (COMPAT_ROOT / relative).resolve()
        destination.relative_to(COMPAT_ROOT)
        source = HOK_ROOT / relative
        current = destination.read_bytes() if destination.is_file() else None
        if current == expected:
            print(f"unchanged: {relative}")
            continue
        if current is not None and current != source.read_bytes():
            accepted = ACCEPTED_PRIOR_OUTPUT_SHA256.get(relative)
            if accepted is None or hashlib.sha256(current).hexdigest().upper() != accepted:
                raise RuntimeError(f"refusing to overwrite independently changed file: {relative}")
        destination.parent.mkdir(parents=True, exist_ok=True)
        temporary = destination.with_name(destination.name + ".doctrine.tmp")
        temporary.write_bytes(expected)
        temporary.replace(destination)
        print(f"wrote: {relative}")


def check(outputs: dict[Path, bytes]) -> bool:
    ok = True
    for relative, expected in outputs.items():
        destination = COMPAT_ROOT / relative
        if not destination.is_file():
            print(f"MISSING: {relative}")
            ok = False
        elif destination.read_bytes() != expected:
            print(f"MISMATCH: {relative}")
            ok = False
        else:
            print(f"OK: {relative}")
    return ok


