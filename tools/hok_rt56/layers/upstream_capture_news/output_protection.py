#20261203_kpopmodder: Preserve upstream_capture_news output protection in the legacy public namespace.
def preflight_outputs(outputs: dict) -> None:
    seen = set()
    for relative, data in outputs.items():
        name = canonical_name(relative)
        if name not in PATHS: continue
        if name in seen: raise ValueError('duplicate capture-news output')
        seen.add(name)
        final = build_outputs()[name]
        if data != final: raise ValueError('unregistered proposed capture-news bytes')
        path = ROOT / name
        if not path.is_file() or path.read_bytes() not in (previous_bytes(), final):
            raise ValueError('independently changed capture-news runtime')


