#20261203_kpopmodder: Preserve korean_second_wave_geography transform entry in the legacy public namespace.
def apply_second_wave_geography(relative: str | Path, data: bytes) -> bytes:
    """Adapt one pinned donor file after the existing ID and cross-border fixes.

    Source hash validation belongs to the caller. This function is intentionally
    not idempotent: a second pass or partial prior edit fails its source guards.
    Unselected files, including state-local dynamic modifiers, remain byte exact.
    """
    relative = Path(relative).as_posix()
    if relative not in TRANSFORM_PATHS:
        return data
    text = data.decode("utf-8")  # Keep the BOM as a codepoint.
    if relative == FOCUS_PATH:
        text = _transform_focus(text)
    elif relative == DECISION_PATH:
        text = _transform_decisions(text)
    else:
        text = _transform_localisation(text)
    return text.encode("utf-8")


