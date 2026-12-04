#20261203_kpopmodder: Preserve upstream_scientists input contracts in the legacy public namespace.
def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest().upper()


def canonical_name(relative: str | Path) -> str:
    path = (ROOT / Path(str(relative).replace("\\", "/"))).resolve()
    name = path.relative_to(ROOT.resolve()).as_posix()
    return next((known for known in PATHS if name.casefold() == known.casefold()), name)


@lru_cache(maxsize=1)
def lock() -> dict:
    config = json.loads(LOCK_PATH.read_text(encoding="utf-8"))
    if (config.get("format") != 1 or config.get("revision") != "2026-11-12-scientists-v3"
            or config.get("base_commit") != "51ac53cbe8c25eeb203b6f6914ce53b0a5cc2c58"
            or config.get("source_commit") != "cdc022eee15fbf7404d4cb30cf2d0102d29e550c"
            or config.get("source_kind") != "reviewed-working-tree-snapshot"
            or config.get("workshop_manifest") != "1963361040482473746"
            or config.get("game_version") != "Operation Postern v1.19.4.2.2da5 (0bdb)"
            or set(config.get("outputs", {})) != PATHS):
        raise ValueError("unreviewed scientist source, host or output inventory")
    for name, record in config["outputs"].items():
        classification = "THREE_WAY_MERGE" if name == NAMES else "ADD"
        if name.endswith(".dds"):
            classification = "ASSET_COPY"
        if (record.get("classification") != classification or record.get("size", 0) <= 0
                or not re.fullmatch("[A-F0-9]{64}", record.get("sha256", ""))):
            raise ValueError(f"unreviewed scientist output contract: {name}")
        if name in OLD:
            if (record.get("previous_snapshot") != "compat_before/" + name
                    or not re.fullmatch("[A-F0-9]{64}", record.get("previous_sha256", ""))
                    or record.get("previous_size", 0) <= 0):
                raise ValueError(f"unreviewed scientist predecessor: {name}")
        elif record.get("previous_snapshot") is not None or record.get("previous_sha256") is not None:
            raise ValueError(f"scientist addition has a false predecessor: {name}")
    followup = config.get("name_exclusions", {})
    if (followup.get("snapshot_root") != "docs/upstream/hok-scientist-name-exclusions-20261112"
            or followup.get("previous_source_manifest_sha256") != config["source_manifest_sha256"]
            or followup.get("intermediate_output_sha256") != "F06C9DE9A35C43A86BA7B76AD447A7E511060A035B2F396C659F8459A320F781"
            or followup.get("intermediate_output_size") != 4733
            or followup.get("excluded_names") != {gender: list(values) for gender, values in EXCLUDED_NAMES.items()}
            or followup.get("final_counts") != {"male": 56, "female": 11, "surnames": 14}):
        raise ValueError("unreviewed additional Korean name exclusions or intermediate output")
    operative = config.get("operative_update", {})
    if (operative.get("snapshot_root") != "docs/upstream/hok-operative-portraits-20261112"
            or operative.get("source_commit") != "f1282d701bc47e47c119ca31faa6082e9e6ed1e6"
            or operative.get("compatibility_base_commit") != "7e29ce80158dfad1635d427f61e5c8b964088adf"
            or operative.get("source_kind") != "reviewed-working-tree-snapshot"
            or operative.get("previous_lock_sha256") != "0AAF49DBCAA34D60DBF63EF063EA11FD2854D0C041CF6C76A7A59DA127738AA3"
            or operative.get("previous_portrait_sha256") != "5E13A8CED8ECEDD70DE77614739C6C2315D98498DE16471ED8BF6363CC2746CC"
            or operative.get("previous_portrait_size") != 1051):
        raise ValueError("unreviewed operative source or scientist portrait predecessor")
    return config


def frozen(relative: str, expected: str, size: int | None = None, *, root: Path = SNAPSHOT) -> bytes:
    path = (root / relative).resolve()
    path.relative_to(root.resolve())
    data = path.read_bytes()
    if sha(data) != expected or (size is not None and len(data) != size):
        raise ValueError(f"scientist frozen input drift: {relative}")
    return data


@lru_cache(maxsize=1)
def manifest() -> dict:
    config = lock()
    result = json.loads(frozen("source-manifest.json", config["source_manifest_sha256"]))
    if (result.get("schema_version") != 1 or result.get("source_commit") != config["source_commit"]
            or result.get("compatibility_baseline", {}).get("commit") != config["base_commit"]
            or set(result.get("sources", {})) != SOURCE_PATHS
            or set(result.get("documents", {})) != DOCUMENTS
            or set(result.get("references", {})) != REFERENCES):
        raise ValueError("scientist snapshot inventory or ancestry drift")
    for group, prefix in (("sources", "source/"), ("documents", "documents/")):
        for name, record in result[group].items():
            if record["snapshot"] != prefix + name:
                raise ValueError(f"scientist snapshot source path drift: {name}")
            frozen(record["snapshot"], record["sha256"], record["size"])
    for name, record in result["references"].items():
        provider, relative = name.split("/", 1)
        root = Path(config["rt56_root" if provider == "RT56" else "vanilla_root"]).resolve()
        path = (root / relative).resolve()
        path.relative_to(root)
        data = path.read_bytes()
        if (Path(record["source_path"]).resolve() != path
                or sha(data) != record["sha256"] or len(data) != record["size"]):
            raise ValueError(f"scientist installed reference drift: {name}")
    game = Path(config["vanilla_root"]) / "launcher-settings.json"
    if json.loads(game.read_text(encoding="utf-8-sig"))["version"] != config["game_version"]:
        raise ValueError("scientist installed game-version drift")
    host = Path(config["rt56_root"])
    acf = (host.parents[2] / "appworkshop_394360.acf").read_text(encoding="utf-8-sig")
    entries = [dict(re.findall(r'"([^"\r\n]+)"\s*"([^"]*)"', body))
               for body in re.findall(r'"820260968"\s*\{([^}]+)\}', acf)]
    if (len(entries) != 2 or any(row.get("manifest") != config["workshop_manifest"] for row in entries)
            or entries[-1].get("latest_manifest") != config["workshop_manifest"]):
        raise ValueError("scientist installed/latest RT56 manifest drift")
    return result


def previous_bytes(relative: str) -> bytes:
    record = lock()["outputs"][relative]
    return frozen(record["previous_snapshot"], record["previous_sha256"], record["previous_size"])


