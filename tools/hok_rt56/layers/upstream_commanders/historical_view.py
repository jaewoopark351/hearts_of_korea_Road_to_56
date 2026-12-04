#20261203_kpopmodder: Preserve upstream_commanders historical view in the legacy public namespace.
def historical_bytes(relative: str | Path, data: bytes) -> bytes:
    #20261120_kpopmodder: Reverse only the separately proven democratic successor before historical commander ancestry.
    from upstream_democratic_support import historical_bytes as democratic_historical
    data = democratic_historical(relative, data)
    name = canonical_name(relative)
    if name in PATHS and sha(data) == lock()['outputs'][name]['sha256']:
        if data != build_outputs()[name]: raise ValueError(f'commander final-output proof failed: {name}')
        return previous_bytes(name)
    return data


