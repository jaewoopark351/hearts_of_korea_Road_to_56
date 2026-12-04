#20261203_kpopmodder: Preserve source_snapshot feature sources in the legacy public namespace.
@lru_cache(maxsize=1)
def feature_update_lock() -> dict:
    lock = json.loads(FEATURE_LOCK_PATH.read_text(encoding="utf-8"))
    if (lock["format"], lock["source_commit"], lock["base_commit"]) != (1, FEATURE_COMMIT, FEATURE_BASE_COMMIT):
        raise ValueError("unreviewed Korean feature source revision")
    if (len(lock["runtime_text"]), len(lock["runtime_assets"]), len(lock["documentation"])) != (30, 28, 51):
        raise ValueError("Korean feature source allowlist changed")
    return lock


def _feature_archive(relative: str, digest: str) -> bytes:
    path = (REPO_ROOT / relative).resolve()
    path.relative_to(FEATURE_SNAPSHOT_ROOT.resolve())
    data = path.read_bytes()
    if sha256(data) != digest:
        raise ValueError(f"Korean feature snapshot drift: {relative}")
    return data


def read_feature_source(relative: str) -> bytes:
    name = Path(relative).as_posix()
    lock = feature_update_lock()
    record = {**lock["runtime_text"], **lock["runtime_assets"], **lock["documentation"]}[name]
    data = _feature_archive(record["snapshot_path"], record["sha256"])
    if len(data) != record["size"]:
        raise ValueError(f"Korean feature source size drift: {name}")
    return data


def _feature_edits(data: bytes, record: dict, reverse: bool = False) -> bytes:
    newline = b"\r\n" if b"\r\n" in data else b"\n"
    for edit in reversed(record["hunks"]) if reverse else record["hunks"]:
        old_key, new_key = ("after", "before") if reverse else ("before", "after")
        old = "\n".join(edit[old_key]).encode("utf-8").replace(b"\n", newline)
        new = "\n".join(edit[new_key]).encode("utf-8").replace(b"\n", newline)
        if not old or data.count(old) != 1:
            raise ValueError("Korean feature hunk is missing or duplicated")
        data = data.replace(old, new, 1)
    return data


def apply_feature_update(relative: str, data: bytes) -> bytes:
    name = Path(relative).as_posix()
    record = feature_update_lock()["runtime_text"].get(name, {})
    if "previous_output_sha256" not in record:
        return data
    if sha256(data) != record["previous_output_sha256"]:
        raise ValueError(f"unreviewed pre-feature output: {name}")
    result = _feature_edits(data, record)
    if sha256(result) != record["output_sha256"]:
        raise ValueError(f"Korean feature merged output drift: {name}")
    return result


def remove_feature_update(relative: str, data: bytes) -> bytes:
    name = Path(relative).as_posix()
    #20261107_kpopmodder: Preserve all feature hashes after recovering the exact pre-split output.
    data = _historical_runtime(name, data)
    #20261101_kpopmodder: Verify and reverse the placement-only overlay before checking the historical feature ancestor.
    data = remove_democratic_layout_update(name, data)
    record = feature_update_lock()["runtime_text"].get(name, {})
    if "previous_output_sha256" not in record:
        return data
    if sha256(data) != record["output_sha256"]:
        raise ValueError(f"Korean feature output differs from reviewed merge: {name}")
    result = _feature_edits(data, record, reverse=True)
    if sha256(result) != record["previous_output_sha256"]:
        raise ValueError(f"Korean feature reversal changed historical output: {name}")
    return result


def feature_addition(relative: str) -> bytes:
    name = Path(relative).as_posix()
    lock = feature_update_lock()
    record = {**lock["runtime_text"], **lock["runtime_assets"]}[name]
    if "previous_output_sha256" in record:
        raise ValueError(f"Korean feature existing file requires its reviewed ancestor: {name}")
    data = read_feature_source(name)
    translated = False
    for edit in record.get("transformations", []):
        if edit["kind"] == "english_translation":
            if not name.startswith("localisation/english/") or translated:
                raise ValueError(f"invalid Korean feature translation target: {name}")
            data = _feature_archive(edit["output_snapshot_path"], record["output_sha256"])
            translated = True
            continue
        if edit["kind"] != "persistent_id_migration" or edit["match"] != "numeric-token":
            raise ValueError(f"unreviewed Korean feature transformation: {name}")
        old, new = edit["before"].encode("utf-8"), edit["after"].encode("utf-8")
        data, count = re.subn(rb"(?<![0-9])" + re.escape(old) + rb"(?![0-9])", lambda _: new, data)
        if count != edit["count"]:
            raise ValueError(f"Korean feature transformation count drift: {name}")
    if record.get("output_checkout") == "crlf":
        data = data.replace(b"\r\n", b"\n").replace(b"\n", b"\r\n")
    if "output_snapshot_path" in record and data != _feature_archive(record["output_snapshot_path"], record["output_sha256"]):
        raise ValueError(f"Korean feature addition differs from its reviewed transformations: {name}")
    if sha256(data) != record["output_sha256"]:
        raise ValueError(f"Korean feature addition drift: {name}")
    return data


def verify_feature_snapshot() -> None:
    lock = feature_update_lock()
    #20261031_kpopmodder: Reject drift in the current host/schema inputs without altering older unresolved source pins.
    roots = (("host_files", Path(r"C:\Program Files (x86)\Steam\steamapps\workshop\content\394360\820260968")),
             ("vanilla_files", Path(r"C:\Program Files (x86)\Steam\steamapps\common\Hearts of Iron IV")))
    for group, root in roots:
        for relative, expected in lock[group].items():
            path = (root / relative).resolve()
            path.relative_to(root.resolve())
            if sha256(path.read_bytes()) != expected:
                raise ValueError(f"Korean feature {group} source drift: {relative}")
    workshop = roots[0][1].parents[2] / "appworkshop_394360.acf"
    entries = re.findall(r'"820260968"\s*\{([^}]+)\}', workshop.read_text(encoding="utf-8"))
    manifests = [re.search(r'"manifest"\s*"(\d+)"', entry) for entry in entries]
    if not manifests or any(item is None or item[1] != lock["workshop_manifest"] for item in manifests):
        raise ValueError("Korean feature RT56 Workshop manifest drift")
    for group in ("runtime_text", "runtime_assets", "documentation"):
        for relative, record in lock[group].items():
            data = read_feature_source(relative)
            blob = subprocess.check_output(git_command() + ["rev-parse", f"{FEATURE_COMMIT}:{relative}"]).decode().strip()
            raw = subprocess.check_output(git_command() + ["cat-file", "blob", record["blob"]])
            if blob != record["blob"] or raw != data:
                raise ValueError(f"Korean feature immutable source drift: {relative}")
            if "previous_output_sha256" in record:
                base_blob = subprocess.check_output(git_command() + ["rev-parse", f"{FEATURE_BASE_COMMIT}:{relative}"]).decode().strip()
                original = subprocess.check_output(git_command() + ["cat-file", "blob", record["base_blob"]])
                if base_blob != record["base_blob"] or sha256(original) != record["base_object_sha256"]:
                    raise ValueError(f"Korean feature immutable base drift: {relative}")
                if _feature_edits(original, record) != data:
                    raise ValueError(f"Korean feature donor changed outside its reviewed hunks: {relative}")
                previous = _feature_archive(record["previous_snapshot_path"], record["previous_output_sha256"])
                apply_feature_update(relative, previous)
            elif group != "documentation":
                feature_addition(relative)
    print(f"PASS Korean feature source: {len(lock['runtime_text'])} runtime text, {len(lock['runtime_assets'])} assets, {len(lock['documentation'])} source records")


#20261101_kpopmodder: Freeze the author's uncommitted democratic placement changes separately from gameplay and prior source locks.
DEMOCRATIC_LAYOUT_LOCK_PATH = Path(__file__).with_name("hok_democratic_layout_lock.json")
DEMOCRATIC_LAYOUT_SNAPSHOT_ROOT = REPO_ROOT / "docs/upstream/hok-democratic-layout-20261101"


