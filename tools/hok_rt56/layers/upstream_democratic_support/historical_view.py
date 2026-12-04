#20261203_kpopmodder: Preserve upstream_democratic_support historical view in the legacy public namespace.
def historical_bytes(relative: str | Path, data: bytes) -> bytes:
    name = canonical_name(relative)
    if name in OLD and sha(data) == lock()['outputs'][name]['sha256']:
        if data != build_outputs()[name]: raise ValueError(f'democratic final-output proof failed: {name}')
        return previous_bytes(name)
    return data


