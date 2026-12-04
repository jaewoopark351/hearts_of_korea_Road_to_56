#20261203_kpopmodder: Preserve upstream_democratic_support output protection in the legacy public namespace.
def preflight_outputs(outputs: dict) -> None:
    seen = set()
    for relative, data in outputs.items():
        name = canonical_name(relative)
        if name not in PATHS: continue
        if name in seen: raise ValueError(f'duplicate democratic output: {name}')
        seen.add(name)
        if data != build_outputs()[name]: raise ValueError(f'unregistered proposed democratic bytes: {name}')
        path = ROOT / name
        allowed = accepted_predecessors(name, build_outputs()[name])
        if path.exists() and (not path.is_file() or path.read_bytes() not in allowed):
            raise ValueError(f'independently changed democratic runtime: {name}')
        if name in OLD and not path.is_file(): raise ValueError(f'missing democratic predecessor: {name}')


