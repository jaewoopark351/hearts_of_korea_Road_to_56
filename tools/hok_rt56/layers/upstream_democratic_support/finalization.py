#20261203_kpopmodder: Preserve upstream_democratic_support finalization in the legacy public namespace.
def finalize_one(relative: str | Path, data: bytes) -> bytes:
    name = canonical_name(relative)
    if name not in PATHS: return data
    final = build_outputs()[name]
    accepted = accepted_predecessors(name, final)
    if data not in accepted: raise ValueError(f'unreviewed democratic predecessor: {name}')
    return final


def accepted_predecessors(name: str, final: bytes) -> tuple[bytes, ...]:
    if name in OLD:
        return final, previous_bytes(name)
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
    return result


