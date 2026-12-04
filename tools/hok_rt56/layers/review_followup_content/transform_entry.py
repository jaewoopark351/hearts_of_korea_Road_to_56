#20261203_kpopmodder: Preserve review_followup_content transform entry in the legacy public namespace.
def apply_civic_numeric(relative: str, data: bytes) -> bytes:
    """Add six metadata fields and one paired key; unknown paths are unchanged.

    Already-patched or structurally changed owned inputs fail closed. The outer
    registered layer must recognise its exact final bytes before calling again.
    """
    name = str(relative).replace("\\", "/")
    if name not in CIVIC_NUMERIC_PATHS:
        return data
    newline = _newline(data)
    if name == EFFECTS_PATH:
        return _effects(data, newline)
    return _locale(name, data, newline)


def apply_followup_content(relative: str, data: bytes) -> bytes:
    """Compose the currently approved content repair without speculative UI edits."""
    return apply_civic_numeric(relative, data)
