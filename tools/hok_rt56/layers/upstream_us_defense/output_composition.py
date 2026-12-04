#20261203_kpopmodder: Preserve upstream_us_defense output composition in the legacy public namespace.
@lru_cache(maxsize=1)
def build_outputs() -> dict[str, bytes]:
    sources = manifest()
    outputs = {}
    for name, record in sources['sources'].items():
        data = frozen(record['snapshot'], record['sha256'], record['size'])
        if name in OLD:
            ancestor = sources['ancestors'][name]
            old = frozen(ancestor['snapshot'], ancestor['sha256'], ancestor['size'])
            data = (merge_focus if name == FOCUS else merge_events)(previous_bytes(name), old, data)
        elif name == ENGLISH:
            tr = sources['translation']
            data = frozen(tr['snapshot'], tr['sha256'], tr['size'])
        expected = lock()['outputs'][name]
        if sha(data) != expected['sha256'] or len(data) != expected['size']:
            raise ValueError(f'US defence generated-output drift: {name}')
        outputs[name] = data
    return outputs


