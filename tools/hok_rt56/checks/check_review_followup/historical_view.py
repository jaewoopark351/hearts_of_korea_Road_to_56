#20261203_kpopmodder: Preserve check_review_followup historical view in the legacy public namespace.
def historical_bytes(relative: str | Path, payload: bytes) -> bytes:
    """Project only an exact independently checked final output to its ancestor.

    Unknown and already-ancestral bytes pass through unchanged so the calling
    historical gate retains its own strict mismatch handling.
    """
    #20261110_kpopmodder: Project only the exact proven industry output before this independent historical content audit.
    from upstream_industry_update import historical_bytes as industry_historical
    payload = industry_historical(relative, payload)
    #20261109_kpopmodder: Verify the later terminology delta before inspecting the unchanged repair ancestor.
    from english_terminology import historical_bytes as terminology_historical
    payload = terminology_historical(relative, payload)
    name = _name(relative)
    if name not in PATHS or not (ROOT / LOCK_RELATIVE).is_file():
        return payload
    record = _load_lock()["outputs"][name]
    if _sha(payload) != record["sha256"]:
        return payload
    before = _frozen_before(name, record)
    verify_pair(name, before, payload)
    return before


