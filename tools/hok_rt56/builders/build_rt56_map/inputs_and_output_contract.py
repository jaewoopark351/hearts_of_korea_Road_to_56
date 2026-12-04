#20261203_kpopmodder: Preserve build_rt56_map inputs and output contract in the legacy public namespace.
class BuildError(RuntimeError):
    pass


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest().upper()


#20261011_kpopmodder: The bounded placement build never reads the changed host railway; full synthesis still verifies its pin.
def verify_inputs(*, buildings_only: bool = False) -> None:
    failures: list[str] = []
    for path, expected in EXPECTED_SHA256.items():
        if buildings_only and path == RT56_ROOT / "map/railways.txt":
            continue
        if not path.is_file():
            failures.append(f"missing: {path}")
            continue
        actual = sha256_bytes(path.read_bytes())
        if actual != expected:
            failures.append(f"changed: {path}\n  expected {expected}\n  actual   {actual}")
    if failures:
        raise BuildError("Pinned source verification failed:\n" + "\n".join(failures))


def assert_output_path(relative: str) -> Path:
    path = (REPO_ROOT / relative).resolve()
    try:
        path.relative_to(REPO_ROOT)
    except ValueError as exc:
        raise BuildError(f"output escapes repository: {path}") from exc
    return path


def write_if_changed(relative: str, data: bytes, apply: bool) -> str:
    path = assert_output_path(relative)
    current = path.read_bytes() if path.is_file() else None
    status = "unchanged" if current == data else "would-write"
    if apply and current != data:
        path.parent.mkdir(parents=True, exist_ok=True)
        temporary = path.with_name(path.name + ".hok-rt56.tmp")
        temporary.write_bytes(data)
        temporary.replace(path)
        status = "written"
    return f"{status:11} {relative} {sha256_bytes(data)}"


