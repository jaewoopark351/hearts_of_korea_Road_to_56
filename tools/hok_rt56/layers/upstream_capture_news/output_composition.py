#20261203_kpopmodder: Preserve upstream_capture_news output composition in the legacy public namespace.
@lru_cache(maxsize=1)
def build_outputs() -> dict[str, bytes]:
    result = generated_bytes()
    record = lock()['outputs'][EVENTS]
    if len(result) != record['size'] or sha(result) != record['sha256']:
        raise ValueError('capture-news generated output drift')
    return {EVENTS: result}


