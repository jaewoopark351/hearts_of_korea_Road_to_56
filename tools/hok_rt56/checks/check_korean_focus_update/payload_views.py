#20261203_kpopmodder: Preserve check_korean_focus_update payload views in the legacy public namespace.
def read_check_payload(path: Path) -> bytes:
    data = path.read_bytes()
    try:
        relative = path.relative_to(ROOT)
    except ValueError:
        return data
    if relative.suffix not in {".txt", ".yml"} or relative.parts[0] not in {
        "common", "events", "history", "localisation", "map"
    }:
        return data
    from korean_state_split import historical_bytes
    return historical_bytes(relative.as_posix(), data)


def read(path: Path) -> Block:
    try:
        return parse(read_check_payload(path).decode("utf-8-sig"))
    except ValueError as exc:
        raise ValueError(f"{path}: {exc}") from exc


#20261012_kpopmodder: Recover the exact pre-civic source for legacy expansion, artwork and AI contracts.
def read_historical(path: Path) -> Block:
    from source_snapshot import civic_update_lock, remove_civic_update
    relative = path.relative_to(ROOT).as_posix()
    record = civic_update_lock()["runtime_text"].get(relative, {})
    #20261020_kpopmodder: Verify and reverse the final shipbuilding layer before checking exact older ancestors.
    #20261031_kpopmodder: Recover the exact pre-feature tree before enforcing the older naval and civic contracts.
    #20261107_kpopmodder: Verify the split layer before reversing the unchanged historical feature/civic contracts.
    data = remove_shipbuilding_update(relative, remove_feature_update(relative, read_check_payload(path)))
    if "previous_output_sha256" in record:
        data = remove_civic_update(relative, data)
    return parse(data.decode("utf-8-sig"))


