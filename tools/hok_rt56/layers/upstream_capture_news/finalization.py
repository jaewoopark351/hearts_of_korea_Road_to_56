#20261203_kpopmodder: Preserve upstream_capture_news finalization in the legacy public namespace.
def finalize_one(relative: str | Path, data: bytes) -> bytes:
    name = canonical_name(relative)
    if name not in PATHS: return data
    final = build_outputs()[name]
    if data not in (previous_bytes(), final):
        raise ValueError(f'unreviewed capture-news predecessor: {name}')
    return final


