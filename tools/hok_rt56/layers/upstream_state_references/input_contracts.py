#20261203_kpopmodder: Preserve upstream_state_references input contracts in the legacy public namespace.
def _sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest().upper()


def _donor(root: Path, relative: str) -> bytes:
    data = (root / relative).read_bytes()
    if _sha(data) != _DONOR_HASHES[relative]:
        raise ValueError(f"reference donor input drift: {relative}")
    return data


def _host(root: Path, relative: str) -> bytes:
    provider, expected = _HOST_INPUTS[relative]
    data = (root.parent / "host" / provider / relative).read_bytes()
    if _sha(data) != expected:
        raise ValueError(f"reference host input drift: {provider}/{relative}")
    return data


