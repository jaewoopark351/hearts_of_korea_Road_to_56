#20261203_kpopmodder: Preserve upstream_civic_display path contracts in the legacy public namespace.
def civic_paths() -> tuple[str, ...]:
    return tuple(_CODE) + _STATE_LOCALES + _SCHOOL_LOCALES


