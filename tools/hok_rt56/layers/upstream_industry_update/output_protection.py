#20261203_kpopmodder: Preserve upstream_industry_update output protection in the legacy public namespace.
def preflight_outputs(outputs: dict) -> None:
    #20261111_kpopmodder: Reject unknown defense bytes before earlier writers inspect their exact historical projection.
    from upstream_us_defense import preflight_outputs as defense_preflight, historical_bytes as defense_historical
    defense_preflight(outputs)
    seen = set()
    for relative, data in outputs.items():
        path = (ROOT / relative).resolve()
        name = canonical_name(path.relative_to(ROOT))
        if path in seen: raise ValueError(f'duplicate industry output: {name}')
        seen.add(path)
        if name not in PATHS: continue
        record = lock()['outputs'][name]
        if defense_historical(name, data) != current_outputs()[name]: raise ValueError(f'unreviewed proposed industry bytes: {name}')
        allowed = {record['previous_sha256'], record['sha256']}
        if name == FOCUS: allowed.add(fission_lock()['sha256'])
        if not path.is_file() or sha(defense_historical(name, path.read_bytes())) not in allowed:
            raise ValueError(f'independently changed industry runtime: {name}')


