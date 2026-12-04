#20261203_kpopmodder: Preserve build_korean_focus_update input contracts in the legacy public namespace.
def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest().upper()


def verify_inputs() -> dict[Path, bytes]:
    """Read all approved inputs once and reject missing or drifted bytes."""
    inputs = {}
    errors = []
    for relative, expected in SOURCE_HASHES.items():
        source = HOK_ROOT / relative
        if not source.is_file():
            errors.append(f"missing pinned source: {source}")
            continue
        data = source.read_bytes()
        actual = sha256_bytes(data)
        if actual != expected:
            errors.append(
                f"source drift: {source}\n  expected {expected}\n  actual   {actual}"
            )
            continue
        if relative.suffix == ".yml":
            language = relative.parts[1]
            if not data.startswith(b"\xef\xbb\xbf" + f"l_{language}:".encode()):
                errors.append(f"unexpected localisation BOM/header: {relative}")
                continue
        inputs[relative] = data
    if errors:
        raise RuntimeError("\n".join(errors))
    return inputs


