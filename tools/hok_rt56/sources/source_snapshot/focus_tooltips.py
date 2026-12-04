#20261203_kpopmodder: Preserve source_snapshot focus tooltips in the legacy public namespace.
@lru_cache(maxsize=1)
def focus_tooltip_update_lock() -> dict:
    lock = json.loads(FOCUS_TOOLTIP_LOCK_PATH.read_text(encoding="utf-8"))
    if (lock["format"], lock["source_kind"], lock["source_commit"], lock["base_commit"],
            lock["path"], lock["focus_id"], lock["decision_id"], lock["checkout"]) != (
        1, "immutable-git-objects", FOCUS_TOOLTIP_COMMIT, "272e7a2f4f30f4739c23440a9f271bbd0acf9878",
        SECOND_WAVE_FOCUS_PATH, "HOK_KOR_cmn_closed_material_cycle",
        "HOK_KOR_cmn_emergency_material_cycle", "crlf"
    ):
        raise ValueError("unreviewed focus decision-tooltip revision or target")
    payloads = []
    for commit_key, blob_key, hash_key in (
        ("base_commit", "base_blob", "base_object_sha256"),
        ("source_commit", "blob", "object_sha256"),
    ):
        blob = subprocess.check_output(git_command() + ["rev-parse", f"{lock[commit_key]}:{lock['path']}"]).decode().strip()
        data = subprocess.check_output(git_command() + ["cat-file", "blob", lock[blob_key]])
        if blob != lock[blob_key] or sha256(data) != lock[hash_key] or b"\r" in data:
            raise ValueError("focus decision-tooltip immutable source drift")
        payloads.append(data)
    base, updated = payloads
    addition = ("\n".join(lock["added_lines"]) + "\n").encode("utf-8")
    if len(lock["added_lines"]) != 2 or lock["added_lines"][1] != "\t\t\tunlock_decision_tooltip = " + lock["decision_id"]:
        raise ValueError("focus decision-tooltip must contain only its contributor note and existing decision notice")
    anchor = focus_tooltip_anchor()
    focus_start = base.index(("\t\tid = " + lock["focus_id"] + "\n").encode())
    focus_end = base.index(b"\n\t}\n", focus_start)
    if (base.count(anchor) != 1 or not focus_start < base.index(anchor) < focus_end
            or updated != base.replace(anchor, anchor + addition, 1)
            or sha256(updated.replace(b"\n", b"\r\n")) != lock["source_sha256"]):
        raise ValueError("focus decision-tooltip changed more than the reviewed two-line source delta")
    return lock


def focus_tooltip_anchor() -> bytes:
    return (b"\t\t\tif = { limit = { has_idea = HOK_KOR_cmn_material_cycle_1 } "
            b"swap_ideas = { remove_idea = HOK_KOR_cmn_material_cycle_1 add_idea = HOK_KOR_cmn_material_cycle_2 } } "
            b"else = { add_ideas = HOK_KOR_cmn_material_cycle_2 }\n")


def apply_focus_tooltip_update(data: bytes) -> bytes:
    lock = focus_tooltip_update_lock()
    if sha256(data) != lock["previous_output_sha256"]:
        raise ValueError("unreviewed pre-tooltip focus output")
    newline = b"\r\n" if b"\r\n" in data else b"\n"
    anchor = focus_tooltip_anchor().replace(b"\n", newline)
    addition = ("\n".join(lock["added_lines"]) + "\n").encode().replace(b"\n", newline)
    if data.count(anchor) != 1:
        raise ValueError("focus decision-tooltip reward anchor is not unique")
    updated = data.replace(anchor, anchor + addition, 1)
    if sha256(updated) != lock["output_sha256"]:
        raise ValueError("focus decision-tooltip output differs from the reviewed merge")
    return updated


def remove_focus_tooltip_update(data: bytes) -> bytes:
    #20261005_kpopmodder: Check historical contracts against the exact ancestor without accepting unrelated focus edits.
    #20261107_kpopmodder: Keep the historical tooltip pin strict below the separate split layer.
    data = _historical_runtime(SECOND_WAVE_FOCUS_PATH, data)
    lock = focus_tooltip_update_lock()
    if sha256(data) != lock["output_sha256"]:
        raise ValueError("unreviewed current focus decision-tooltip output")
    newline = b"\r\n" if b"\r\n" in data else b"\n"
    addition = ("\n".join(lock["added_lines"]) + "\n").encode().replace(b"\n", newline)
    if data.count(addition) != 1:
        raise ValueError("focus decision-tooltip notice is missing or duplicated")
    previous = data.replace(addition, b"", 1)
    if sha256(previous) != lock["previous_output_sha256"]:
        raise ValueError("focus decision-tooltip reversal changed historical gameplay")
    return previous


#20261010_kpopmodder: Pin six prerequisite edits independently of all historical world and gameplay inputs.
FOCUS_PREREQUISITE_COMMIT = "af6fccf2248311c01565c796555ed334ec685015"
FOCUS_PREREQUISITE_LOCK_PATH = Path(__file__).with_name("hok_focus_prerequisite_update_lock.json")
FOCUS_PREREQUISITE_IDS = (
    "HOK_KOR_nrsc_military_administration", "HOK_KOR_nrsc_interservice_liaison",
    "HOK_KOR_cm_court_clerks", "HOK_KOR_cm_public_patronage",
    "HOK_KOR_cmn_export_invoices", "HOK_KOR_cmn_ore_classification",
)


