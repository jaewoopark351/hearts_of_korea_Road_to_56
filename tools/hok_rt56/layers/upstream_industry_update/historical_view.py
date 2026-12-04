#20261203_kpopmodder: Preserve upstream_industry_update historical view in the legacy public namespace.
def historical_bytes(relative: str | Path, data: bytes) -> bytes:
    #20261111_kpopmodder: Prove the later bilateral-defense delta before enforcing unchanged industry and fission ancestry.
    from upstream_us_defense import historical_bytes as defense_historical
    data = defense_historical(relative, data)
    name = canonical_name(relative)
    data = fission_historical(name, data)
    if name in PATHS and sha(data) == lock()['outputs'][name]['sha256']:
        if data != build_outputs()[name]: raise ValueError(f'industry final-output proof failed: {name}')
        return previous_bytes(name)
    return data


