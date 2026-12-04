#20261203_kpopmodder: Preserve upstream_scientists finalization in the legacy public namespace.
def finalize_one(relative: str | Path, data: bytes) -> bytes:
    name = canonical_name(relative)
    if name not in PATHS:
        return data
    final = build_outputs()[name]
    accepted = (final, previous_bytes(name)) if name in OLD else (final,)
    if name == NAMES:
        accepted += (initial_names(),)
    elif name == PORTRAITS:
        accepted += (scientist_portraits(),)
    if data not in accepted:
        raise ValueError(f"unreviewed scientist predecessor: {name}")
    return final


