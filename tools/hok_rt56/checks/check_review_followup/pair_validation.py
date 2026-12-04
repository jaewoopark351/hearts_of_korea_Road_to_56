#20261203_kpopmodder: Preserve check_review_followup pair validation in the legacy public namespace.
def verify_pair(name: str | Path, before: bytes, after: bytes) -> None:
    """Check the permitted delta independently, without consulting generators."""
    relative = _name(name)
    _require(relative in PATHS, f"unreviewed follow-up output: {relative}")
    if relative == EFFECTS:
        _check_effects(before, after)
    elif relative in {ENGLISH, KOREAN}:
        _check_locale(relative, before, after)
    else:
        _check_map(before, after)


