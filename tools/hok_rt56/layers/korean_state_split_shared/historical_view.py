#20261203_kpopmodder: Preserve korean_state_split_shared historical view in the legacy public namespace.
def remove_shared(relative: str, data: bytes, state_id_map: Mapping[int, int], *, before: bytes,
                  expected_after_sha256: str | None = None) -> bytes:
    """Restore exact frozen predecessor bytes only after full forward replay matches."""
    if expected_after_sha256 is not None and hashlib.sha256(data).hexdigest().upper() != expected_after_sha256.upper():
        raise SplitSharedError(f"shared split output hash mismatch: {relative}")
    if apply_shared(relative, before, state_id_map) != data:
        raise SplitSharedError(f"shared split cannot reverse independently changed output: {relative}")
    return before


#20261108_kpopmodder: Reuse the existing nine-state Korean hooks as a pure transform of the new pinned host bytes.
