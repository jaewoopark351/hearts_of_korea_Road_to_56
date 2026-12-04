#20261203_kpopmodder: Preserve build_east_asia_overrides input contracts in the legacy public namespace.
class BuildError(RuntimeError):
    pass


@dataclass(frozen=True)
class TextFormat:
    newline: str
    bom: bool
    final_newline: bool


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest().upper()


def verify_inputs() -> None:
    failures: list[str] = []
    for path, expected in EXPECTED_SHA256.items():
        if not path.is_file():
            failures.append(f"missing: {path}")
            continue
        actual = sha256(path.read_bytes())
        if actual != expected:
            failures.append(f"changed: {path}\n  expected {expected}\n  actual   {actual}")
    if failures:
        raise BuildError("Pinned source verification failed:\n" + "\n".join(failures))


