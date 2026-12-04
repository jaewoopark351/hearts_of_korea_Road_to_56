#20261203_kpopmodder: Preserve upstream_industry_update output composition in the legacy public namespace.
def preview_outputs() -> dict[str, bytes]:
    verify_inputs()
    return {name: (apply_focus(previous_bytes(name)) if name == FOCUS else
                   apply_decisions(previous_bytes(name)) if name == DECISIONS else
                   apply_locale(name, previous_bytes(name))) for name in sorted(PATHS)}


@lru_cache(maxsize=1)
def build_outputs() -> dict[str, bytes]:
    result = preview_outputs()
    for name, data in result.items():
        record = lock()['outputs'][name]
        if sha(data) != record['sha256'] or len(data) != record['size']:
            raise ValueError(f'industry generated output drift: {name}')
    return result


