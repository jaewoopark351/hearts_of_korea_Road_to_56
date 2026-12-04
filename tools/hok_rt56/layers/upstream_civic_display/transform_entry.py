#20261203_kpopmodder: Preserve upstream_civic_display transform entry in the legacy public namespace.
def apply_civic_display(relative: str, base: bytes, donor_root: Path) -> bytes:
    """Apply only the reviewed civic UI delta; unrelated paths retain exact bytes."""
    relative = relative.replace("\\", "/")
    if relative not in civic_paths():
        return base
    text = _text(base)
    if relative in _CODE:
        after = _text((donor_root / relative).read_bytes())
        before = _before_code(relative, after)
        result = _replay(text, before, after)
        if _replay(result, after, before) != text:
            raise ValueError("civic display reversal did not preserve the caller's bytes")
        #20261109_kpopmodder: Keep the engine-confirmed recovery UI repair separate from immutable donor display bytes.
        if relative == "events/HOK_KOR_civic_events.txt":
            result = _hide_recovery_sync(result)
    elif relative in _STATE_LOCALES:
        result = _state_locale(relative, text, donor_root)
    else:
        result = _school_locale(relative, text, donor_root)
    return _encode(result, base)


