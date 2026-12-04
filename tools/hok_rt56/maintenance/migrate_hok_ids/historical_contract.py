#20261203_kpopmodder: Preserve migrate_hok_ids historical contract in the legacy public namespace.
def _migration_ancestor(relative: str, data: bytes) -> bytes:
    current = remove_shipbuilding_update(relative, remove_feature_update(relative, data))
    if relative == "common/decisions/KOR_decision.txt":
        from source_snapshot import civic_update_lock, remove_civic_update
        civic_hash = civic_update_lock()["runtime_text"][relative]["output_sha256"]
        if hashlib.sha256(current).hexdigest().upper() == civic_hash:
            current = remove_civic_update(relative, current)
    return current


def _finalize_migration(relative: str, migrated: bytes) -> bytes:
    from korean_state_split import compat_before, finalize_one, lock
    record = lock().get("outputs", {}).get(relative, {})
    if record.get("previous_sha256"):
        previous = compat_before(relative)
        # Preserve the existing migration contract's newline-only equivalence;
        # the immutable compatibility snapshot itself remains byte/hash checked.
        if canonical_text_bytes(_migration_ancestor(relative, previous)) != canonical_text_bytes(migrated):
            raise ValueError(f"state-split prior output changed its strict ID-migration ancestor: {relative}")
        migrated = previous
    return finalize_one(relative, migrated)


