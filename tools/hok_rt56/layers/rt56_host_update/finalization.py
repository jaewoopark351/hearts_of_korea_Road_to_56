#20261203_kpopmodder: Preserve rt56_host_update finalization in the legacy public namespace.
def finalize_one(relative: str | Path, data: bytes) -> bytes:
    if not LOCK_PATH.is_file():
        return data
    name = Path(relative).as_posix()
    record = lock()['outputs'].get(name)
    if not record:
        return data
    if sha(data) not in {record['previous_sha256'], record['sha256']}:
        raise ValueError(f'unreviewed preceding host output: {name}')
    return build_outputs()[name]


