#20261203_kpopmodder: Preserve source_snapshot shipbuilding sources in the legacy public namespace.
@lru_cache(maxsize=1)
def shipbuilding_update_lock() -> dict:
    lock = json.loads(SHIPBUILDING_LOCK_PATH.read_text(encoding="utf-8"))
    if (lock["format"], lock["source_kind"], lock["source_commit"], lock["compatibility_base_commit"],
            len(lock["runtime_text"]), len(lock["runtime_assets"]), len(lock["documentation"])) != (
        1, "reviewed-working-tree-snapshot", "d4031aaa0c1f85bb89b0e6ca21d041beade8bd26",
        "1cb07066bc929489293a21f9418f3d427cfab8a6", 7, 2, 8
    ) or {p for p, r in lock["runtime_text"].items() if "previous_output_sha256" in r} != SHIPBUILDING_MODIFIED_PATHS:
        raise ValueError("unreviewed shipbuilding source revision or runtime inventory")
    expected_keys = {name + suffix for name in ("HOK_KOR_enact_emergency_special_shipbuilding", "HOK_KOR_emergency_special_shipbuilding") for suffix in ("", "_desc")}
    if set(lock["english_values"]) != expected_keys:
        raise ValueError("shipbuilding English translation key inventory drift")
    for relative, expected in lock["preserved_historical_locks"].items():
        #20261020_kpopmodder: Accept only the captured raw bytes or their separately pinned LF checkout, preserving JSON content across Git filters.
        data = (REPO_ROOT / relative).read_bytes()
        exact_lf = b"\r" not in data and sha256(data) == lock["preserved_historical_lock_lf_sha256"][relative]
        if sha256(data) != expected and not exact_lf:
            raise ValueError(f"shipbuilding changed a historical source lock: {relative}")
    return lock


def read_shipbuilding_source(relative: str) -> bytes:
    relative = Path(relative).as_posix()
    lock = shipbuilding_update_lock()
    records = {**lock["runtime_text"], **lock["runtime_assets"], **lock["documentation"]}
    record = records[relative]
    path = (REPO_ROOT / record["snapshot_path"]).resolve()
    path.relative_to(SHIPBUILDING_SNAPSHOT_ROOT.resolve())
    data = path.read_bytes()
    if len(data) != record["size"] or sha256(data) != record["sha256"]:
        raise ValueError(f"shipbuilding frozen source drift: {relative}")
    return data


def _shipbuilding_edits(data: bytes, record: dict, reverse: bool = False) -> bytes:
    newline = b"\r\n" if b"\r\n" in data else b"\n"
    for edit in reversed(record["edits"]) if reverse else record["edits"]:
        before, after = ("after_lines", "before_lines") if reverse else ("before_lines", "after_lines")
        old = ("\n".join(edit[before]) + "\n").encode().replace(b"\n", newline)
        new = ("\n".join(edit[after]) + "\n").encode().replace(b"\n", newline)
        if data.count(old) != 1:
            raise ValueError("shipbuilding hunk anchor missing or duplicated")
        data = data.replace(old, new, 1)
    return data


def apply_shipbuilding_update(relative: str, data: bytes) -> bytes:
    relative = Path(relative).as_posix()
    record = shipbuilding_update_lock()["runtime_text"].get(relative, {})
    if "previous_output_sha256" not in record:
        return data
    if sha256(data) != record["previous_output_sha256"]:
        raise ValueError(f"unreviewed pre-shipbuilding output: {relative}")
    result = _shipbuilding_edits(data, record)
    if sha256(result) != record["output_sha256"]:
        raise ValueError(f"shipbuilding merged output drift: {relative}")
    return result


def remove_shipbuilding_update(relative: str, data: bytes) -> bytes:
    relative = Path(relative).as_posix()
    #20261107_kpopmodder: Keep existing naval output hashes beneath a verified state-split reversal.
    data = _historical_runtime(relative, data)
    record = shipbuilding_update_lock()["runtime_text"].get(relative, {})
    if "previous_output_sha256" not in record:
        return data
    if sha256(data) != record["output_sha256"]:
        raise ValueError(f"shipbuilding output differs from reviewed merge: {relative}")
    result = _shipbuilding_edits(data, record, reverse=True)
    if sha256(result) != record["previous_output_sha256"]:
        raise ValueError(f"shipbuilding reversal changed historical output: {relative}")
    return result


def shipbuilding_addition(relative: str) -> bytes:
    relative = Path(relative).as_posix()
    lock = shipbuilding_update_lock()
    record = {**lock["runtime_text"], **lock["runtime_assets"]}[relative]
    if "previous_output_sha256" in record:
        raise ValueError(f"shipbuilding existing output requires a reviewed ancestor: {relative}")
    data = read_shipbuilding_source(relative)
    if relative.startswith("localisation/english/"):
        data = ENGLISH_ROW.sub(lambda row: row[1] + lock["english_values"][row[2]] + row[5],
                               data.decode("utf-8-sig")).encode("utf-8-sig")
    if sha256(data) != record["output_sha256"]:
        raise ValueError(f"shipbuilding addition output drift: {relative}")
    return data


def verify_shipbuilding_snapshot() -> None:
    lock = shipbuilding_update_lock()
    for group in ("runtime_text", "runtime_assets", "documentation"):
        for relative, record in lock[group].items():
            data = read_shipbuilding_source(relative)
            if "previous_output_sha256" in record:
                blob = subprocess.check_output(git_command() + ["rev-parse", f"{lock['source_commit']}:{relative}"]).decode().strip()
                original = subprocess.check_output(git_command() + ["cat-file", "blob", record["base_blob"]])
                if blob != record["base_blob"] or sha256(original) != record["base_object_sha256"]:
                    raise ValueError(f"shipbuilding immutable base drift: {relative}")
                if _shipbuilding_edits(original, record).replace(b"\r\n", b"\n") != data.replace(b"\r\n", b"\n"):
                    raise ValueError(f"shipbuilding donor changed outside the reviewed hunk: {relative}")
            elif group != "documentation":
                shipbuilding_addition(relative)
    print("PASS shipbuilding frozen source: 7 runtime text, 2 DDS, 8 source documents/assets; three reviewed source hunks")


#20261031_kpopmodder: Keep the new Korean systems as a reversible, immutable overlay over the reviewed RT56 outputs.
FEATURE_LOCK_PATH = Path(__file__).with_name("hok_feature_update_lock.json")
FEATURE_SNAPSHOT_ROOT = REPO_ROOT / "docs/upstream/hok-feature-integration-20261031"
FEATURE_COMMIT = "07de265c1e992abb6584bdfcdf140320188c07f9"
FEATURE_BASE_COMMIT = "860efe7a3513148dc6964b7e0e3dfafd19addfb7"


