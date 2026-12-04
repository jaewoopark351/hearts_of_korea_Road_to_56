#20261203_kpopmodder: Preserve source_snapshot policy sources in the legacy public namespace.
@lru_cache(maxsize=1)
def policy_update_lock() -> dict:
    lock = json.loads(POLICY_UPDATE_LOCK_PATH.read_text(encoding="utf-8"))
    if (lock["format"], lock["source_kind"], lock["base_commit"]) != (
        1, "reviewed-working-tree-delta", SECOND_WAVE_COMMIT
    ):
        raise ValueError("unreviewed policy update source revision")
    records = {**lock["runtime_text"], **lock["documentation"]}
    if len(lock["runtime_text"]) != 10 or len(lock["documentation"]) != 7 or len(records) != 17:
        raise ValueError("unexpected policy update inventory")
    digest = sha256("\n".join(sorted(records)).encode("utf-8"))
    if digest != lock["paths_sha256"] or digest != "4625FFACADB78451D9105BB25BC7B14558D6CA01B6D597AC13E91D7EEDB20E3F":
        raise ValueError("policy update allowlist mismatch")
    for relative in records:
        path = Path(relative)
        if path.is_absolute() or any(part in (".", "..") for part in relative.split("/")) or any(c in relative for c in "\\:"):
            raise ValueError(f"unsafe policy update source path: {relative}")
    for relative, expected in lock["preserved_historical_locks"].items():
        if sha256((REPO_ROOT / relative).read_bytes()) != expected:
            raise ValueError(f"historical source lock changed during policy update: {relative}")
    return lock


@lru_cache(maxsize=17)
def read_policy_source(relative: str | Path) -> bytes:
    relative = Path(relative).as_posix()
    lock = policy_update_lock()
    record = {**lock["runtime_text"], **lock["documentation"]}[relative]
    # Verify the base path as well as its blob; a new document must be absent in the base tree.
    rows = subprocess.check_output(git_command() + ["ls-tree", lock["base_commit"], "--", relative])
    blob = rows.split()[2].decode() if rows else ""
    if blob != record["base_blob"]:
        raise ValueError(f"policy update base provenance mismatch: {relative}")
    base = subprocess.check_output(git_command() + ["cat-file", "blob", blob]) if blob else b""
    if sha256(base) != record["base_object_sha256"]:
        raise ValueError(f"policy update base hash mismatch: {relative}")
    lines = base.decode("utf-8").replace("\r\n", "\n").splitlines(keepends=True)
    result, cursor = [], 0
    for start, end, replacement in record["edits"]:
        if not 0 <= cursor <= start <= end <= len(lines) or any("\r" in line for line in replacement):
            raise ValueError(f"invalid policy update line edit: {relative}")
        result.extend(lines[cursor:start])
        result.extend(replacement)
        cursor = end
    result.extend(lines[cursor:])
    mode = record["newline"]
    if mode not in ("lf", "crlf", "mixed"):
        raise ValueError(f"invalid policy update newline mode: {relative}")
    crlf_lines = set(record.get("crlf_lines", []))
    data = "".join(line.replace("\n", "\r\n") if mode == "crlf" or index in crlf_lines else line
                   for index, line in enumerate(result)).encode("utf-8")
    if len(data) != record["size"] or sha256(data) != record["sha256"]:
        raise ValueError(f"policy update reconstructed source mismatch: {relative}")
    return data


def export_policy_documents(check_only: bool = False) -> int:
    pending = {}
    lock = policy_update_lock()
    # Preflight all source bytes, including gameplay, before exporting any document.
    for relative in (*lock["runtime_text"], *lock["documentation"]):
        data = read_policy_source(relative)
        if relative not in lock["documentation"]:
            continue
        target = POLICY_UPDATE_DOCUMENTATION_ROOT / relative.removeprefix("docs/")
        if target.exists():
            if target.read_bytes() != data:
                raise ValueError(f"modified policy source document: {relative}")
        elif check_only:
            raise ValueError(f"policy source document missing: {relative}")
        else:
            pending[target] = data
    for target, data in pending.items():
        target.parent.mkdir(parents=True, exist_ok=True)
        with target.open("xb") as handle:
            handle.write(data)
    return len(pending)


