#20261203_kpopmodder: Preserve upstream_industry_update finalization in the legacy public namespace.
def finalize_one(relative: str | Path, data: bytes) -> bytes:
    #20261111_kpopmodder: Retain the approved defense module after every earlier generated output owner.
    from upstream_us_defense import finalize_one as defense_finalize, historical_bytes as defense_historical
    data = defense_historical(relative, data)
    name = canonical_name(relative)
    if name not in PATHS: return defense_finalize(relative, data)
    record = lock()['outputs'][name]
    allowed = {record['previous_sha256'], record['sha256']}
    if name == FOCUS: allowed.add(fission_lock()['sha256'])
    if sha(data) not in allowed:
        raise ValueError(f'unreviewed industry predecessor: {name}')
    return defense_finalize(relative, current_outputs()[name])


