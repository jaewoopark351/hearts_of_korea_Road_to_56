#20261203_kpopmodder: Preserve upstream_us_defense historical view in the legacy public namespace.
def historical_bytes(relative: str | Path, data: bytes) -> bytes:
    #20261114_kpopmodder: Verify the later commander delta before unchanged bilateral and industry ancestry.
    from upstream_commanders import historical_bytes as commander_historical
    data = commander_historical(relative, data)
    name = canonical_name(relative)
    if name in OLD and sha(data) == lock()['outputs'][name]['sha256']:
        if data != build_outputs()[name]: raise ValueError(f'US defence final proof failed: {name}')
        return previous_bytes(name)
    return data


