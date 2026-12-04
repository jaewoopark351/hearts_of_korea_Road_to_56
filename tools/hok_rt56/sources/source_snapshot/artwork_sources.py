#20261203_kpopmodder: Preserve source_snapshot artwork sources in the legacy public namespace.
@lru_cache(maxsize=1)
def icon_lock() -> dict:
    lock = json.loads(ICON_LOCK_PATH.read_text(encoding="utf-8"))
    if (lock["format"], lock["source_kind"], lock["base_commit"]) != (
        1, "uncommitted-working-tree", "698b6eb160efbaa04a4d43846330ba002f5e8cc7"
    ):
        raise ValueError("unreviewed artwork source-lock revision")
    if len(lock["runtime_assets"]) != 92 or len(lock["reference_inputs"]) != 4:
        raise ValueError("expected 89 textures, three registries and four reference inputs")
    for relative in icon_records(lock):
        path = Path(relative)
        if path.is_absolute() or ".." in path.parts or "\\" in relative:
            raise ValueError(f"unsafe artwork source path: {relative}")
    return lock


def icon_records(lock: dict | None = None) -> dict:
    lock = icon_lock() if lock is None else lock
    return {relative: record for group in ("runtime_assets", "reference_inputs", "documentation")
            for relative, record in lock[group].items()}


def read_icon_source(relative: str | Path) -> bytes:
    relative = Path(relative).as_posix()
    record = icon_records()[relative]
    data = (ICON_ROOT / relative).read_bytes()
    if len(data) != record["size"] or sha256(data) != record["sha256"]:
        raise ValueError(f"artwork source drift: {relative}")
    return data


def ensure_icon_snapshot(check_only: bool = False) -> int:
    records = icon_records()
    existing = {path.relative_to(ICON_ROOT).as_posix() for path in ICON_ROOT.rglob("*") if path.is_file()}
    if existing - set(records):
        raise ValueError(f"unexpected artwork cache files: {sorted(existing - set(records))}")
    pending = {}
    for relative, record in records.items():
        target = ICON_ROOT / relative
        if target.exists():
            read_icon_source(relative)
            continue
        if check_only:
            raise ValueError(f"artwork cache missing: {relative}; run source_snapshot.py --import-icons")
        data = (DONOR_ROOT / relative).read_bytes()
        if len(data) != record["size"] or sha256(data) != record["sha256"]:
            raise ValueError(f"donor artwork differs from reviewed snapshot: {relative}")
        pending[relative] = data
    # Preflight every source before materializing any new cache file.
    for relative, data in pending.items():
        target = ICON_ROOT / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        with target.open("xb") as handle:
            handle.write(data)
    return len(pending)


