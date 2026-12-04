#20261203_kpopmodder: Preserve prune_non_korean_content input contracts in the legacy public namespace.
class PruneError(RuntimeError):
    pass


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest().upper()


def verify_sources() -> None:
    for path, expected in EXPECTED_SHA256.items():
        if not path.is_file():
            raise PruneError(f"missing pinned donor source: {path}")
        actual = sha256(path.read_bytes())
        if actual != expected:
            raise PruneError(f"pinned donor changed: {path}\nexpected {expected}\nactual   {actual}")


