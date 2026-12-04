#20261203_kpopmodder: Preserve source_snapshot prospecting sources in the legacy public namespace.
@lru_cache(maxsize=1)
def prospecting_lock() -> dict:
    lock = json.loads(PROSPECTING_LOCK_PATH.read_text(encoding="utf-8"))
    if (lock["format"], lock["source_kind"], len(lock["additions"])) != (
        1, "reviewed-working-tree-snapshot", 6
    ) or lock["focus"]["previous_output_sha256"] != democratic_layout_lock()["runtime_text"][SECOND_WAVE_FOCUS_PATH]["output_sha256"]:
        raise ValueError("unreviewed Korean prospecting source or preceding focus output")
    return lock


def _prospecting_notice() -> bytes:
    return ("\r\n".join(prospecting_lock()["focus"]["notice"]) + "\r\n").encode("utf-8")


def _insert_prospecting_notice(data: bytes, state: bytes) -> bytes:
    if data.count(POHANG_FOCUS_ID) != 1:
        raise ValueError("expected one Pohang focus definition")
    offset = data.index(POHANG_REWARD, data.index(POHANG_FOCUS_ID)) + len(POHANG_REWARD)
    if not data.startswith(b"\t\t\t" + state + b" = {\r\n\t\t\t\tadd_resource = { ", offset):
        raise ValueError("Pohang focus reward anchor changed")
    return data[:offset] + _prospecting_notice() + data[offset:]


def apply_prospecting_focus(data: bytes) -> bytes:
    record = prospecting_lock()["focus"]
    if sha256(data) != record["previous_output_sha256"]:
        raise ValueError("unreviewed pre-prospecting focus output")
    result = _insert_prospecting_notice(data, b"920")
    if sha256(result) != record["output_sha256"]:
        raise ValueError("Pohang decision notice differs from the reviewed focus merge")
    return result


def remove_prospecting_focus(data: bytes) -> bytes:
    #20261107_kpopmodder: Recover the exact existing prospecting tree before checking its immutable notice hash.
    data = _historical_runtime(SECOND_WAVE_FOCUS_PATH, data)
    notice = _prospecting_notice()
    if notice not in data:
        return data
    record = prospecting_lock()["focus"]
    if sha256(data) != record["output_sha256"]:
        raise ValueError("unreviewed prospecting focus output")
    result = data.replace(notice, b"", 1)
    if sha256(result) != record["previous_output_sha256"]:
        raise ValueError("Pohang notice reversal changed the preceding focus output")
    return result


@lru_cache(maxsize=1)
def prospecting_additions() -> dict[Path, bytes]:
    lock = prospecting_lock()
    outputs = {}
    for relative, record in lock["additions"].items():
        path = (PROSPECTING_SNAPSHOT / relative).resolve()
        path.relative_to(PROSPECTING_SNAPSHOT.resolve())
        data = path.read_bytes()
        if sha256(data) != record["sha256"]:
            raise ValueError(f"prospecting snapshot drift: {relative}")
        if relative == PROSPECTING_DECISIONS:
            header, body = data.split(b"\r\n", 1)
            for old, new in ((b"1029", b"1144"), (b"1030", b"920")):
                body, count = re.subn(rb"\b" + old + rb"\b", new, body)
                if count != 6:
                    raise ValueError(f"prospecting state reference count changed: {old!r}")
            data = b"\r\n".join((header, lock["decision_note"].encode("utf-8"), body))
        elif path.suffix == ".yml":
            header, body = data.split(b"\r\n", 1)
            if header == b"\xef\xbb\xbfl_english:":
                for key, value in lock["english"].items():
                    pattern = rb'(?m)^ ' + re.escape(key.encode("ascii")) + rb':0 "[^"\r\n]*"(?=\r$)'
                    row = f' {key}:0 "{value}"'.encode("utf-8")
                    body, count = re.subn(pattern, lambda _: row, body)
                    if count != 1:
                        raise ValueError(f"prospecting translation key changed: {key}")
            elif header != b"\xef\xbb\xbfl_korean:":
                raise ValueError(f"unreviewed prospecting locale: {relative}")
            data = b"\r\n".join((header, lock["localisation_note"].encode("utf-8"), body))
        if sha256(data) != record["output_sha256"]:
            raise ValueError(f"prospecting output differs from its reviewed merge: {relative}")
        outputs[Path(relative)] = data
    return outputs


@lru_cache(maxsize=1)
def read_prospecting_audio() -> bytes:
    record = prospecting_lock()["audio"]
    revision = f"{record['source_commit']}:{PROSPECTING_AUDIO}"
    blob = subprocess.check_output(git_command() + ["rev-parse", revision]).decode().strip()
    data = subprocess.check_output(git_command() + ["cat-file", "blob", blob])
    if blob != record["source_blob"] or sha256(data) != record["sha256"]:
        raise ValueError("unreviewed Sinarirang donor source")
    return data


def verify_prospecting_snapshot() -> None:
    lock = prospecting_lock()
    revision = f"{lock['working_tree_base']}:{SECOND_WAVE_FOCUS_PATH}"
    source = subprocess.check_output(git_command() + ["show", revision])
    source = source.replace(b"\r\n", b"\n").replace(b"\n", b"\r\n")
    if sha256(_insert_prospecting_notice(source, b"1030")) != lock["focus"]["source_sha256"]:
        raise ValueError("Pohang notice differs from the reviewed donor working tree")
    prospecting_additions()
    read_prospecting_audio()


#20261020_kpopmodder: Reuse the reviewed English translation only for the port's existing keys and RT56-specific wording.
ENGLISH_TRANSLATION_LOCK_PATH = Path(__file__).with_name("hok_english_translation_lock.json")
ENGLISH_COMMENT_LOCK_PATH = Path(__file__).with_name("hok_english_comment_translation_lock.json")
ENGLISH_TRANSLATION_ARCHIVE = REPO_ROOT / "docs/upstream/hok-english-20261020"
ENGLISH_ROW = re.compile(r'(?m)^([ \t]*([A-Za-z0-9_.-]+):(\d*)[ \t]+")((?:[^"\\\r\n]|\\[^\r\n])*)("[ \t]*(?:#[^\r\n]*)?\r?$)')
ENGLISH_TOKENS = re.compile(r'\$[^$\r\n]+\$|\[(?:\?|[A-Z][A-Za-z0-9_]*\.|Get)[^\]\r\n]+\]|§.|£[A-Za-z0-9_]+|@[A-Z][A-Z0-9]{2}')


