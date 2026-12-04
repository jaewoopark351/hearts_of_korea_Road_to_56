#20261203_kpopmodder: Preserve migrate_doctrines input contracts in the legacy public namespace.
def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest().upper()


def verify_sources() -> None:
    errors = []
    for path, expected in EXPECTED_SHA256.items():
        if not path.is_file():
            errors.append(f"missing source: {path}")
            continue
        actual = sha256(path)
        if actual != expected:
            errors.append(
                f"source drift: {path}\n  expected {expected}\n  actual   {actual}"
            )
    if errors:
        raise RuntimeError("\n".join(errors))


