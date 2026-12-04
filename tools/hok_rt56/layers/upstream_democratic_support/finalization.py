#20261203_kpopmodder: Preserve upstream_democratic_support finalization in the legacy public namespace.
def finalize_one(relative: str | Path, data: bytes) -> bytes:
    name = canonical_name(relative)
    #20261205_kpopmodder: Carry the checked startup and focus successor through existing owner-specific finalization.
    from upstream_december_update import finalize_one as december_finalize
    if name not in PATHS: return december_finalize(relative, data)
    final = build_outputs()[name]
    accepted = accepted_predecessors(name, final)
    if data not in accepted: raise ValueError(f'unreviewed democratic predecessor: {name}')
    return final


def accepted_predecessors(name: str, final: bytes) -> tuple[bytes, ...]:
    if name in OLD:
        #20261205_kpopmodder: Admit the exact reviewed November focus output as well as its historical predecessor.
        from upstream_december_update import historical_bytes as december_historical
        return final, previous_bytes(name), december_historical(name, final)
    if name == JAPANESE_EFFECTS:
        predecessor = source(name)
        if (sha(predecessor) != JAPANESE_PRE_ADAPTATION_SHA256
                or len(predecessor) != lock()['outputs'][name]['integration_predecessor_size']):
            raise ValueError('Japanese nonleader adaptation source drift')
        return final, predecessor
    return (final,)


def finalize_outputs(outputs: dict, *, owner: str) -> dict:
    result = {name:finalize_one(name,data) for name,data in outputs.items()}
    if owner == 'focus':
        paths = bool(result) and isinstance(next(iter(result)), Path)
        for name in sorted(PATHS - OLD):
            result[Path(name) if paths else name] = build_outputs()[name]
    #20261205_kpopmodder: Add the new direct arsenal and submarine definitions only to the Korean focus output family.
    from upstream_december_update import finalize_outputs as december_finalize_outputs
    return december_finalize_outputs(result, owner=owner)


