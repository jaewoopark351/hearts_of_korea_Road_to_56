#20261203_kpopmodder: Preserve upstream_democratic_support historical view in the legacy public namespace.
def historical_bytes(relative: str | Path, data: bytes) -> bytes:
    #20261205_kpopmodder: Verify the exact December successor before retaining every November source/output assertion.
    from upstream_december_update import historical_bytes as december_historical
    data = december_historical(relative, data)
    name = canonical_name(relative)
    if name in OLD and sha(data) == lock()['outputs'][name]['sha256']:
        if data != december_historical(name, build_outputs()[name]): raise ValueError(f'democratic final-output proof failed: {name}')
        return previous_bytes(name)
    return data


