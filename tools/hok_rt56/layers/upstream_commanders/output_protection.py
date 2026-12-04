#20261203_kpopmodder: Preserve upstream_commanders output protection in the legacy public namespace.
def preflight_outputs(outputs: dict) -> None:
    #20261120_kpopmodder: Guard raw successor bytes and inspect only their exact registered commander view.
    from upstream_democratic_support import preflight_outputs as democratic_preflight, historical_bytes as democratic_historical
    democratic_preflight(outputs)
    seen = set()
    for relative, data in outputs.items():
        name = canonical_name(relative)
        if name not in PATHS: continue
        if name in seen: raise ValueError(f'duplicate commander output: {name}')
        seen.add(name)
        final = build_outputs()[name]
        if democratic_historical(name, data) != final: raise ValueError(f'unregistered proposed commander bytes: {name}')
        path = ROOT / name
        if not path.is_file() or democratic_historical(name, path.read_bytes()) not in (previous_bytes(name), final):
            raise ValueError(f'independently changed commander runtime: {name}')


