#20261203_kpopmodder: Preserve check_review_followup input contracts in the legacy public namespace.
def _require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def _sha(payload: bytes) -> str:
    return hashlib.sha256(payload).hexdigest().upper()


def _name(relative: str | Path) -> str:
    name = str(relative).replace("\\", "/")
    return next((protected for protected in PATHS if protected.casefold() == name.casefold()), name)


def _load_lock() -> dict:
    config = json.loads((ROOT / LOCK_RELATIVE).read_text(encoding="utf-8"))
    _require(config.get("format") == 1 and config.get("revision") == REVISION,
             "unreviewed follow-up lock format or revision")
    _require(config.get("base_commit") == BASE_COMMIT,
             "unreviewed follow-up base commit")
    _require(str(config.get("workshop_manifest")) == MANIFEST,
             "unreviewed follow-up Workshop manifest")
    records = config.get("outputs", {})
    _require(set(records) == PATHS, "follow-up output allowlist changed")
    for name, record in records.items():
        _require(record.get("previous_snapshot") == "before/" + name,
                 f"follow-up ancestor path changed: {name}")
        for key in ("previous_sha256", "sha256"):
            _require(isinstance(record.get(key), str)
                     and re.fullmatch(r"[0-9A-F]{64}", record[key]) is not None,
                     f"invalid follow-up {key}: {name}")
        _require(record["previous_sha256"] != record["sha256"],
                 f"follow-up has no actual delta: {name}")
        _require(record.get("classification") in {
            "ADD", "USE_RT56", "THREE_WAY_MERGE", "OVERRIDE", "BINARY_MERGE", "ASSET_COPY"
        }, f"missing follow-up integration classification: {name}")
    return config


def _frozen_before(name: str, record: dict) -> bytes:
    snapshot = (ROOT / SNAPSHOT_RELATIVE).resolve()
    source = (snapshot / record["previous_snapshot"]).resolve()
    source.relative_to(snapshot)
    payload = source.read_bytes()
    _require(_sha(payload) == record["previous_sha256"],
             f"follow-up frozen ancestor hash mismatch: {name}")
    return payload


