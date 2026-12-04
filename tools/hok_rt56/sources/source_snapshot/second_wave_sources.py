#20261203_kpopmodder: Preserve source_snapshot second wave sources in the legacy public namespace.
@lru_cache(maxsize=1)
def second_wave_lock() -> dict:
    lock = json.loads(SECOND_WAVE_LOCK_PATH.read_text(encoding="utf-8"))
    if (lock["format"], lock["source_kind"], lock["commit"]) != (
        1, "immutable-git-objects", SECOND_WAVE_COMMIT
    ):
        raise ValueError("unreviewed second-wave source-lock revision")
    if {group: len(lock[group]) for group in ("runtime_text", "runtime_assets", "documentation")} != {
        "runtime_text": 58, "runtime_assets": 231, "documentation": 37
    }:
        raise ValueError("unexpected second-wave source inventory")
    records = second_wave_records(lock)
    if len(records) != 326 or len({path.casefold() for path in records}) != len(records):
        raise ValueError("duplicate second-wave source paths")
    for relative, record in records.items():
        path = Path(relative)
        if path.is_absolute() or any(part in (".", "..") for part in relative.split("/")) or any(c in relative for c in "\\:"):
            raise ValueError(f"unsafe second-wave source path: {relative}")
        if record["commit"] != SECOND_WAVE_COMMIT:
            raise ValueError(f"unreviewed second-wave file commit: {relative}")
    paths_hash = sha256("\n".join(sorted(records)).encode("utf-8"))
    if paths_hash != lock["paths_sha256"] or paths_hash != "08CCAD1FD3C67200B3E4C63EE3FF33EE6CB570240B095DECC8E083A0FD64C18E":
        raise ValueError("second-wave allowlist mismatch")
    expected_new = (set(lock["runtime_text"]) | set(lock["runtime_assets"])) - {SECOND_WAVE_FOCUS_PATH}
    if set(lock["absent_before_import"]) != expected_new or len(expected_new) != 288:
        raise ValueError("second-wave previous-output inventory mismatch")
    if lock["accepted_previous_outputs"] != {
        SECOND_WAVE_FOCUS_PATH: "D33DC929878F3CBB2750164086D9B0120C2DAC2ED45B994C5384A720E8D15C22"
    }:
        raise ValueError("unreviewed previous Korean focus output")
    for relative, expected in lock["preserved_historical_locks"].items():
        if sha256((REPO_ROOT / relative).read_bytes()) != expected:
            raise ValueError(f"historical source lock changed during second-wave integration: {relative}")
    return lock


def second_wave_records(lock: dict | None = None) -> dict:
    lock = second_wave_lock() if lock is None else lock
    return {relative: record for group in ("runtime_text", "runtime_assets", "documentation")
            for relative, record in lock[group].items()}


@lru_cache(maxsize=1)
def verify_second_wave_provenance() -> None:
    rows = subprocess.check_output(git_command() + ["ls-tree", "-rz", "--full-tree", SECOND_WAVE_COMMIT])
    tree = {}
    for row in rows.split(b"\0"):
        if not row:
            continue
        meta, relative = row.split(b"\t", 1)
        mode, kind, blob = meta.decode().split()
        if kind == "blob" and mode in ("100644", "100755"):
            tree[relative.decode("utf-8")] = blob
    for relative, record in second_wave_records().items():
        if tree.get(relative) != record["blob"]:
            raise ValueError(f"second-wave source provenance mismatch: {SECOND_WAVE_COMMIT}:{relative}")


def read_second_wave_source(relative: str | Path) -> bytes:
    relative = Path(relative).as_posix()
    record = second_wave_records()[relative]
    verify_second_wave_provenance()
    data = (SECOND_WAVE_ROOT / relative).read_bytes()
    if len(data) != record["size"] or sha256(data) != record["sha256"]:
        raise ValueError(f"second-wave source cache drift: {relative}")
    return data


def ensure_second_wave_snapshot(check_only: bool = False) -> int:
    verify_second_wave_provenance()
    records = second_wave_records()
    existing = {path.relative_to(SECOND_WAVE_ROOT).as_posix() for path in SECOND_WAVE_ROOT.rglob("*") if path.is_file()}
    if existing - set(records):
        raise ValueError(f"unexpected second-wave source cache files: {sorted(existing - set(records))}")
    pending = {}
    for relative, record in records.items():
        target = SECOND_WAVE_ROOT / relative
        if target.exists():
            read_second_wave_source(relative)
            continue
        if check_only:
            raise ValueError(f"second-wave cache missing: {relative}; run source_snapshot.py --import-second-wave")
        payload = subprocess.check_output(git_command() + ["cat-file", "blob", record["blob"]])
        if sha256(payload) != record["object_sha256"]:
            raise ValueError(f"second-wave Git blob hash mismatch: {relative}")
        data = checkout_bytes(payload, record)
        if len(data) != record["size"]:
            raise ValueError(f"second-wave checkout size mismatch: {relative}")
        pending[relative] = data
    # Check the complete allowlist before creating any missing file, and never overwrite cached evidence.
    for relative, data in pending.items():
        target = SECOND_WAVE_ROOT / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        with target.open("xb") as handle:
            handle.write(data)
    return len(pending)


#20260923_kpopmodder: Preserve selected upstream specifications and credits as byte-exact archival documents.
def export_second_wave_documents(check_only: bool = False) -> int:
    pending = {}
    for relative in second_wave_lock()["documentation"]:
        if not relative.startswith("docs/"):
            raise ValueError(f"unexpected second-wave document location: {relative}")
        data = read_second_wave_source(relative)
        target = SECOND_WAVE_DOCUMENTATION_ROOT / relative.removeprefix("docs/")
        if target.exists():
            if target.read_bytes() != data:
                raise ValueError(f"modified upstream document; refusing overwrite: {target.relative_to(REPO_ROOT)}")
            continue
        if check_only:
            raise ValueError(f"upstream document missing: {target.relative_to(REPO_ROOT)}; run source_snapshot.py --export-second-wave-docs")
        pending[target] = data
    for target, data in pending.items():
        target.parent.mkdir(parents=True, exist_ok=True)
        with target.open("xb") as handle:
            handle.write(data)
    return len(pending)


SECOND_WAVE_RUNTIME_PATHS = tuple(sorted(set(second_wave_lock()["runtime_text"]) | set(second_wave_lock()["runtime_assets"])))
SECOND_WAVE_ASSET_PATHS = tuple(second_wave_lock()["runtime_assets"])
SECOND_WAVE_SPRITE_PATHS = tuple(path for path in second_wave_lock()["runtime_text"] if path.startswith("interface/"))
SECOND_WAVE_SUPPORT_PATHS = tuple(path for path in second_wave_lock()["runtime_text"] if path != SECOND_WAVE_FOCUS_PATH and not path.startswith("interface/"))
SECOND_WAVE_DOCUMENTATION_PATHS = tuple(second_wave_lock()["documentation"])
#20261003_kpopmodder: Derive prose output ownership from the unchanged historical localisation allowlist.
PROSE_UPDATE_RUNTIME_PATHS = tuple(prose_update_lock()["runtime_text"])


#20261020_kpopmodder: Freeze only the author's emergency shipbuilding delta after the existing RT56 and English layers.
SHIPBUILDING_LOCK_PATH = Path(__file__).with_name("hok_shipbuilding_update_lock.json")
SHIPBUILDING_SNAPSHOT_ROOT = REPO_ROOT / "docs/upstream/hok-emergency-shipbuilding-20261020"
SHIPBUILDING_MODIFIED_PATHS = frozenset((SECOND_WAVE_FOCUS_PATH, "common/ideas/korea.txt", "common/decisions/KOR_decision.txt"))


