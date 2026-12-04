#20261203_kpopmodder: Preserve upstream_content_update finalization in the legacy public namespace.
def finalize_one(relative: str | Path, data: bytes) -> bytes:
    if not LOCK_PATH.exists():
        return data
    #20261109_kpopmodder: Nested older finalizers inspect the proven ancestor of a later review-final payload.
    from review_followup import historical_bytes as review_historical
    data=review_historical(relative,data)
    name = Path(relative).as_posix()
    record = lock().get('outputs',{}).get(name)
    if not record:
        return data
    if sha(data)==record['sha256']:
        return data
    if sha(data)!=record.get('previous_sha256'):
        raise ValueError(f'unreviewed ancestor for November content: {name}')
    return build_outputs()[name]

def addition_paths(owner: str | None = None) -> tuple[str,...]:
    if not LOCK_PATH.exists():
        return ()
    return tuple(name for name,record in lock().get('outputs',{}).items()
                 if record.get('previous_sha256') is None and (owner is None or record['owner']==owner))

def finalize_outputs(outputs: dict, *, owner: str) -> dict:
    result = {name:finalize_one(name,data) for name,data in outputs.items()}
    path_keys = bool(outputs) and isinstance(next(iter(outputs)),Path)
    for name in addition_paths(owner):
        result[Path(name) if path_keys else name] = build_outputs()[name]
    return result


