#20261203_kpopmodder: Preserve check_review_followup check composition in the legacy public namespace.
def verify_current() -> dict[str, int]:
    """Read and check the actual four outputs; do not write or launch anything."""
    from english_terminology import historical_bytes as terminology_historical
    config = _load_lock()
    for name, record in config["outputs"].items():
        before = _frozen_before(name, record)
        after = terminology_historical(name, (ROOT / name).read_bytes())
        _require(_sha(after) == record["sha256"], f"follow-up current output hash mismatch: {name}")
        verify_pair(name, before, after)
    _check_current_geography()
    return {"outputs": 4, "guarded_metadata_fields": 6, "bilingual_key_pairs": 1, "removed_map_rows": 1}


