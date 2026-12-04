#20261203_kpopmodder: Preserve english_terminology historical view in the legacy public namespace.
def historical_bytes(relative: str | Path, data: bytes) -> bytes:
    """Only exact registered final bytes may stand in for the earlier contract."""
    name = canonical_name(relative)
    if name not in PATHS:
        return data
    if sha(data) == lock()['outputs'][name]['sha256']:
        if data != build_outputs()[name]:
            raise ValueError(f'English terminology final-output proof failed: {name}')
        return previous_bytes(name)
    return data


