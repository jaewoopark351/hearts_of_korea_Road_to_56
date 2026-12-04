#20261203_kpopmodder: Preserve upstream_us_defense finalization in the legacy public namespace.
def finalize_one(relative: str | Path, data: bytes) -> bytes:
    #20261114_kpopmodder: Retain the commander delta when this owner is invoked after older finalizers.
    from upstream_commanders import finalize_one as commander_finalize, historical_bytes as commander_historical
    data = commander_historical(relative, data)
    name = canonical_name(relative)
    if name not in PATHS: return commander_finalize(relative, data)
    record = lock()['outputs'][name]
    if sha(data) not in {record['sha256'], record.get('previous_sha256')}:
        raise ValueError(f'unreviewed US defence predecessor: {name}')
    return commander_finalize(relative, build_outputs()[name])


def finalize_outputs(outputs: dict, *, owner: str) -> dict:
    result = {name: finalize_one(name, data) for name, data in outputs.items()}
    path_keys = bool(outputs) and isinstance(next(iter(outputs)), Path)
    if owner == 'focus':
        for name in sorted(PATHS - OLD):
            if not any(canonical_name(p) == name for p in result): result[Path(name) if path_keys else name] = build_outputs()[name]
    #20261120_kpopmodder: Add only the reviewed democratic assets and definitions to the Korean focus owner.
    from upstream_democratic_support import finalize_outputs as democratic_finalize_outputs
    return democratic_finalize_outputs(result, owner=owner)


