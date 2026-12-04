#20261203_kpopmodder: Preserve korean_state_split_content transform entry in the legacy public namespace.
def apply_content(relative: str, data: bytes, *, before: bytes | None = None,
                  after: bytes | None = None,
                  mapping: dict[int, int] | None = None) -> bytes:
    """Apply selected donor changes over the already integrated port output."""
    if relative not in _CONTENT_PATHS:
        return data
    before, after, mapping = _inputs(relative, before, after, mapping)
    if relative == "localisation/english/HOK_KOR_industry_expansion_l_english.yml":
        return _english_industry(data, before, after, False)
    return _apply_hunks(relative, data, before, after, mapping, False)


def remove_content(relative: str, data: bytes, *, before: bytes | None = None,
                   after: bytes | None = None,
                   mapping: dict[int, int] | None = None) -> bytes:
    """Recover the exact preceding port layer for historical lock checks."""
    if relative not in _CONTENT_PATHS:
        return data
    before, after, mapping = _inputs(relative, before, after, mapping)
    if relative == "localisation/english/HOK_KOR_industry_expansion_l_english.yml":
        return _english_industry(data, before, after, True)
    return _apply_hunks(relative, data, before, after, mapping, True)


