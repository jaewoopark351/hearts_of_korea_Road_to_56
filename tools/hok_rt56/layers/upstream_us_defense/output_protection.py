#20261203_kpopmodder: Preserve upstream_us_defense output protection in the legacy public namespace.
def preflight_outputs(outputs: dict) -> None:
    #20261114_kpopmodder: Protect raw commander outputs while validating exact bilateral predecessor bytes.
    from upstream_commanders import preflight_outputs as commander_preflight, historical_bytes as commander_historical
    commander_preflight(outputs)
    seen = set()
    for relative, data in outputs.items():
        name = canonical_name(relative)
        if name not in PATHS: continue
        if name in seen: raise ValueError(f'duplicate US defence output: {name}')
        seen.add(name)
        if commander_historical(name, data) != build_outputs()[name]: raise ValueError(f'unregistered proposed US defence bytes: {name}')
        path, record = ROOT / name, lock()['outputs'][name]
        if path.exists() and (not path.is_file() or sha(commander_historical(name, path.read_bytes())) not in
                             {record['sha256'], record.get('previous_sha256')}):
            raise ValueError(f'independently changed US defence runtime: {name}')
        if name in OLD and not path.is_file(): raise ValueError(f'missing US defence predecessor: {name}')


