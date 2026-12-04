#20261203_kpopmodder: Preserve source_snapshot localisation sources in the legacy public namespace.
@lru_cache(maxsize=1)
def localisation_update_lock() -> dict:
    lock = json.loads(LOCALISATION_UPDATE_LOCK_PATH.read_text(encoding="utf-8"))
    if (lock["format"], lock["source_kind"], lock["commit"]) != (
        1, "immutable-git-objects", LOCALISATION_UPDATE_COMMIT
    ):
        raise ValueError("unreviewed localisation source revision")
    records = lock["runtime_text"]
    paths = sorted(records)
    changed = subprocess.check_output(git_command() + [
        "diff-tree", "--no-commit-id", "--name-only", "-r", LOCALISATION_UPDATE_COMMIT
    ]).decode().splitlines()
    if len(paths) != 28 or paths != changed or sha256("\n".join(paths).encode()) != lock["paths_sha256"]:
        raise ValueError("localisation update allowlist mismatch")
    for relative, record in records.items():
        if not re.fullmatch(r"localisation/(english|korean)/HOK_KOR_[a-z_]+_l_\1\.yml", relative):
            raise ValueError(f"unsafe localisation update path: {relative}")
        blob = subprocess.check_output(git_command() + [
            "rev-parse", f"{LOCALISATION_UPDATE_COMMIT}:{relative}"
        ]).decode().strip()
        if blob != record["blob"] or record["checkout"] != "raw":
            raise ValueError(f"localisation update provenance mismatch: {relative}")
    for relative, expected in lock["preserved_historical_locks"].items():
        if sha256((REPO_ROOT / relative).read_bytes()) != expected:
            raise ValueError(f"historical source lock changed during localisation update: {relative}")
    return lock


@lru_cache(maxsize=28)
def read_localisation_source(relative: str | Path) -> bytes:
    relative = Path(relative).as_posix()
    record = localisation_update_lock()["runtime_text"][relative]
    data = subprocess.check_output(git_command() + ["cat-file", "blob", record["blob"]])
    if len(data) != record["size"] or sha256(data) != record["sha256"] or sha256(data) != record["object_sha256"]:
        raise ValueError(f"localisation source hash mismatch: {relative}")
    language = Path(relative).parts[1]
    if not data.startswith(b"\xef\xbb\xbf" + f"l_{language}:\n".encode()):
        raise ValueError(f"localisation source BOM/header mismatch: {relative}")
    for number, line in enumerate(data.decode("utf-8-sig").splitlines()[1:], 2):
        if line.strip() and not line.lstrip().startswith("#") and not re.fullmatch(
            r'\s+[A-Za-z0-9_.-]+:\d+ "(?:[^"\\]|\\.)*"\s*', line
        ):
            raise ValueError(f"malformed localisation source: {relative}:{number}")
    return data


#20261003_kpopmodder: Keep the prose snapshot independent of the donor's later working-tree changes.
