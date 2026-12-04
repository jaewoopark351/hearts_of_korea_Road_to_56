#20261203_kpopmodder: Preserve upstream_commanders finalization in the legacy public namespace.
def finalize_one(relative: str | Path, data: bytes) -> bytes:
    #20261120_kpopmodder: Preserve the reviewed democratic successor after all inherited commander outputs.
    from upstream_democratic_support import finalize_one as democratic_finalize, historical_bytes as democratic_historical
    data = democratic_historical(relative, data)
    name = canonical_name(relative)
    if name not in PATHS: return democratic_finalize(relative, data)
    final = build_outputs()[name]
    if data not in (previous_bytes(name), final): raise ValueError(f'unreviewed commander predecessor: {name}')
    return democratic_finalize(relative, final)


