#20261203_kpopmodder: Preserve upstream_content_update historical view in the legacy public namespace.
def historical_bytes(relative: str | Path, data: bytes) -> bytes:
    if not LOCK_PATH.exists():
        return data
    name = Path(relative).as_posix()
    record = lock().get('outputs',{}).get(name)
    if record and record.get('previous_sha256') and sha(data)==record['sha256']:
        return frozen(lock()['inputs'][name]['snapshot_path'],record['previous_sha256'])
    return data

