#20261203_kpopmodder: Preserve rt56_host_update historical view in the legacy public namespace.
def legacy_shared_inputs() -> dict[str, bytes]:
    if not LOCK_PATH.is_file():
        return {}
    verify_manifest()
    records = lock()['legacy_shared_inputs']
    if set(records) != {SEA, JAP}:
        raise ValueError('historical shared input allowlist drift')
    return {name: frozen(record['snapshot_path']) for name, record in records.items()}


def historical_generator_input(relative: str | Path, data: bytes) -> bytes:
    """Reverse only a registered current-host nine-state intermediate."""
    if not LOCK_PATH.is_file():
        return data
    name = Path(relative).as_posix()
    record = lock()['outputs'].get(name)
    if record and record.get('intermediate_sha256') == sha(data):
        return frozen(lock()['legacy_shared_inputs'][name]['snapshot_path'])
    return data


def historical_bytes(relative: str | Path, data: bytes) -> bytes:
    if not LOCK_PATH.is_file():
        return data
    record = lock()['outputs'].get(Path(relative).as_posix())
    if record and sha(data) == record['sha256']:
        return frozen(record['previous_snapshot'])
    return data


