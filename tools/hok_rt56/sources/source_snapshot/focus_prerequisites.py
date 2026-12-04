#20261203_kpopmodder: Preserve source_snapshot focus prerequisites in the legacy public namespace.
def _replace_focus_prerequisite_lines(data: bytes, edit: dict, reverse: bool = False) -> bytes:
    newline = b"\r\n" if b"\r\n" in data else b"\n"
    before, after = ("after_lines", "before_lines") if reverse else ("before_lines", "after_lines")
    old = "\n".join(edit[before]).encode("utf-8").replace(b"\n", newline)
    new = "\n".join(edit[after]).encode("utf-8").replace(b"\n", newline)
    identifier = ("\t\tid = " + edit["focus_id"]).encode() + newline
    if data.count(identifier) != 1 or data.count(old) != 1:
        raise ValueError(f"prerequisite update target is not unique: {edit['focus_id']}")
    start = data.index(identifier)
    end = data.index(newline + b"\t}" + newline, start)
    if not start < data.index(old) < end or data.index(old) + len(old) > end:
        raise ValueError(f"prerequisite update escaped its focus: {edit['focus_id']}")
    return data.replace(old, new, 1)


@lru_cache(maxsize=1)
def prerequisite_update_lock() -> dict:
    lock = json.loads(FOCUS_PREREQUISITE_LOCK_PATH.read_text(encoding="utf-8"))
    if (lock["format"], lock["source_kind"], lock["source_commit"], lock["base_commit"],
            lock["path"], lock["checkout"], lock["snapshot_root"]) != (
        1, "immutable-git-objects", FOCUS_PREREQUISITE_COMMIT, FOCUS_TOOLTIP_COMMIT,
        SECOND_WAVE_FOCUS_PATH, "crlf", "docs/upstream/hok-prerequisite-update-20261010"
    ) or tuple(edit["focus_id"] for edit in lock["edits"]) != FOCUS_PREREQUISITE_IDS:
        raise ValueError("unreviewed focus prerequisite revision or target inventory")
    if lock["previous_output_sha256"] != focus_tooltip_update_lock()["output_sha256"]:
        raise ValueError("prerequisite overlay must follow the exact historical tooltip output")
    payloads = []
    for commit_key, blob_key, hash_key in (
        ("base_commit", "base_blob", "base_object_sha256"),
        ("source_commit", "blob", "object_sha256"),
    ):
        blob = subprocess.check_output(git_command() + ["rev-parse", f"{lock[commit_key]}:{lock['path']}"]).decode().strip()
        data = subprocess.check_output(git_command() + ["cat-file", "blob", lock[blob_key]])
        if blob != lock[blob_key] or sha256(data) != lock[hash_key] or b"\r" in data:
            raise ValueError("focus prerequisite immutable source drift")
        payloads.append(data)
    expected = payloads[0]
    for edit in lock["edits"]:
        expected = _replace_focus_prerequisite_lines(expected, edit)
    if expected != payloads[1] or sha256(expected.replace(b"\n", b"\r\n")) != lock["source_sha256"]:
        raise ValueError("focus prerequisite source changed outside the six reviewed edits")
    changed_docs = subprocess.check_output(git_command() + [
        "diff", "--name-only", lock["base_commit"], lock["source_commit"], "--", "docs"
    ]).decode().splitlines()
    if sorted(lock["documentation"]) != changed_docs or len(changed_docs) != 7:
        raise ValueError("focus prerequisite documentation inventory mismatch")
    snapshot_root = (REPO_ROOT / lock["snapshot_root"]).resolve()
    for relative, record in lock["documentation"].items():
        if record["snapshot_path"] != "documents/" + relative:
            raise ValueError(f"unsafe prerequisite snapshot path: {relative}")
        target = (snapshot_root / record["snapshot_path"]).resolve()
        target.relative_to(snapshot_root)
        blob = subprocess.check_output(git_command() + ["rev-parse", f"{lock['source_commit']}:{relative}"]).decode().strip()
        raw = subprocess.check_output(git_command() + ["cat-file", "blob", record["blob"]])
        if (blob != record["blob"] or len(raw) != record["size"] or sha256(raw) != record["sha256"]
                or target.read_bytes() != raw):
            raise ValueError(f"focus prerequisite source documentation drift: {relative}")
    return lock


def apply_focus_prerequisite_update(data: bytes) -> bytes:
    lock = prerequisite_update_lock()
    if sha256(data) != lock["previous_output_sha256"]:
        raise ValueError("unreviewed pre-prerequisite focus output")
    updated = data
    for edit in lock["edits"]:
        updated = _replace_focus_prerequisite_lines(updated, edit)
    if sha256(updated) != lock["output_sha256"]:
        raise ValueError("focus prerequisite output differs from the reviewed merge")
    return updated


def remove_focus_prerequisite_update(data: bytes) -> bytes:
    #20261010_kpopmodder: Recover the byte-exact tooltip ancestor for existing preservation gates.
    #20261107_kpopmodder: Keep the historical prerequisite pin strict below the separate split layer.
    data = _historical_runtime(SECOND_WAVE_FOCUS_PATH, data)
    lock = prerequisite_update_lock()
    if sha256(data) != lock["output_sha256"]:
        raise ValueError("unreviewed current focus prerequisite output")
    previous = data
    for edit in reversed(lock["edits"]):
        previous = _replace_focus_prerequisite_lines(previous, edit, reverse=True)
    if sha256(previous) != lock["previous_output_sha256"]:
        raise ValueError("focus prerequisite reversal changed historical gameplay")
    return previous



#20261010_kpopmodder: Keep the royal prerequisite, supply-layout and courier-lifetime delta separate from prior locks.
ROYAL_UPDATE_COMMIT = "4d8241e3cd33ebbceaca9650ab36b9891a22b56d"
ROYAL_UPDATE_LOCK_PATH = Path(__file__).with_name("hok_royal_update_lock.json")
ROYAL_IDEA_PATH = "common/ideas/HOK_KOR_royal_followup.txt"
ROYAL_FOCUS_IDS = (
    "HOK_KOR_am_petition_calendar", "HOK_KOR_am_granary_ledgers", "HOK_KOR_am_relief_dispatches",
    "HOK_KOR_am_regimental_returns", "HOK_KOR_am_nco_examinations", "HOK_KOR_am_reserve_cadre",
    "HOK_KOR_am_mobilization_review", "HOK_KOR_am_technical_memorials",
    "HOK_KOR_am_civil_service_practicum", "HOK_KOR_am_merit_registers",
    "HOK_KOR_hw_dispatch_codes", "HOK_KOR_hw_courier_relays", "HOK_KOR_hw_signal_logs",
    "HOK_KOR_hw_relay_exercises", "HOK_KOR_hw_provincial_inventory",
)
ROYAL_IDEA_IDS = ("HOK_KOR_hw_courier_service_1", "HOK_KOR_hw_courier_service_2")


