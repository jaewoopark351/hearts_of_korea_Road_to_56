#20261203_kpopmodder: Preserve build_integration_manifest historical payloads in the legacy public namespace.
def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest().upper()


#20261107_kpopmodder: Keep historical audit layers on exact pre-split bytes without changing their source pins.
def pre_state_split_bytes(relative: str | Path, data: bytes) -> bytes:
    from korean_state_split import historical_bytes
    return historical_bytes(relative, data)


#20261020_kpopmodder: Audit earlier integration layers against their frozen pre-translation bytes.
#20261020_kpopmodder: Undo the bounded shipbuilding overlay before auditing earlier English and gameplay layers.
def pre_shipbuilding_bytes(relative: str | Path, data: bytes) -> bytes:
    #20261031_kpopmodder: Require the exact feature output before restoring the independently pinned earlier layers.
    name = Path(relative).as_posix()
    return remove_shipbuilding_update(name, remove_feature_update(name, pre_state_split_bytes(name, data)))


def historical_output_bytes(relative: str) -> bytes:
    return remove_english_translation(
        relative, pre_shipbuilding_bytes(relative, (REPO_ROOT / relative).read_bytes())
    )


def historical_output_sha256(relative: str) -> str:
    return hashlib.sha256(historical_output_bytes(relative)).hexdigest().upper()


