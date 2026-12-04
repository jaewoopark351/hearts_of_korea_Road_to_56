#20261203_kpopmodder: Preserve upstream_capture_news historical view in the legacy public namespace.
def historical_bytes(relative: str | Path, data: bytes) -> bytes:
    name = canonical_name(relative)
    if name in PATHS and sha(data) == lock()['outputs'][name]['sha256']:
        if data != build_outputs()[name]: raise ValueError('capture-news final-output proof failed')
        return previous_bytes()
    return data


