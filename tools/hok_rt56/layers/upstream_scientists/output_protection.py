#20261203_kpopmodder: Preserve upstream_scientists output protection in the legacy public namespace.
def preflight_outputs(outputs: dict) -> None:
    seen = set()
    for relative, data in outputs.items():
        name = canonical_name(relative)
        if name not in PATHS:
            continue
        if name in seen:
            raise ValueError(f"duplicate scientist output: {name}")
        seen.add(name)
        final = build_outputs()[name]
        if data != final:
            raise ValueError(f"unregistered proposed scientist bytes: {name}")
        path = ROOT / name
        accepted = (final, previous_bytes(name)) if name in OLD else (final,)
        if name == NAMES:
            accepted += (initial_names(),)
        elif name == PORTRAITS:
            accepted += (scientist_portraits(),)
        if path.exists() and (not path.is_file() or path.read_bytes() not in accepted):
            raise ValueError(f"independently changed scientist runtime: {name}")
        if name in OLD and not path.is_file():
            raise ValueError(f"missing scientist predecessor: {name}")


