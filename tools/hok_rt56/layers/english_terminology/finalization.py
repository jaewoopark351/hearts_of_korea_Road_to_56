#20261203_kpopmodder: Preserve english_terminology finalization in the legacy public namespace.
def finalize_one(relative: str | Path, data: bytes) -> bytes:
    name = canonical_name(relative)
    if name not in PATHS:
        return data
    record = lock()['outputs'][name]
    if sha(data) not in (record['previous_sha256'], record['sha256']):
        raise ValueError(f'unreviewed English terminology predecessor: {name}')
    return build_outputs()[name]


