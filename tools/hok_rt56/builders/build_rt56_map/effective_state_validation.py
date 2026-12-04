#20261203_kpopmodder: Preserve build_rt56_map effective state validation in the legacy public namespace.
def parse_state(data: bytes, source: str) -> tuple[int, set[int]]:
    clean = re.sub(rb"#.*", b"", data)
    id_match = re.search(rb"\bid\s*=\s*([0-9]+)", clean)
    province_match = re.search(rb"\bprovinces\s*=\s*\{([^{}]*)\}", clean, re.DOTALL)
    if not id_match or not province_match:
        raise BuildError(f"could not parse state definition: {source}")
    return int(id_match.group(1)), {int(value) for value in re.findall(rb"[0-9]+", province_match.group(1))}


def validate_effective_states(state_outputs: dict[str, bytes], definition: bytes) -> None:
    states: dict[int, tuple[str, set[int]]] = {}
    for path in (RT56_ROOT / "history/states").glob("*.txt"):
        state_id, provinces = parse_state(path.read_bytes(), str(path))
        if state_id in states:
            raise BuildError(f"duplicate state ID {state_id} in RT56 baseline")
        states[state_id] = (str(path), provinces)
    for relative, data in state_outputs.items():
        state_id, provinces = parse_state(data, relative)
        states[state_id] = (relative, provinces)

    province_owners: dict[int, list[int]] = defaultdict(list)
    for state_id, (_, provinces) in states.items():
        for province_id in provinces:
            province_owners[province_id].append(state_id)
    duplicates = {province: owners for province, owners in province_owners.items() if len(owners) > 1}
    if duplicates:
        sample = list(sorted(duplicates.items()))[:20]
        raise BuildError(f"province membership duplicated across effective states: {sample}")

    definition_rows = parse_definition(definition)
    land = {
        province
        for province, row in definition_rows.items()
        if province != 0 and row[3][4] == b"land"
    }
    missing = sorted(land - set(province_owners))
    undefined = sorted(set(province_owners) - set(definition_rows))
    if missing or undefined:
        raise BuildError(
            f"effective state closure failed: missing land provinces={missing[:20]}, "
            f"undefined state provinces={undefined[:20]}"
        )
    for province in PROVINCE_ID_MAP.values():
        if len(province_owners.get(province, [])) != 1:
            raise BuildError(f"new province {province} is not owned by exactly one state")

    for relative, data in state_outputs.items():
        state_id, _ = parse_state(data, relative)
        static_vps = {
            int(numbers[0])
            for block in re.findall(rb"(?<!state_)\bvictory_points\s*=\s*\{[^{}]*\}", data)
            if (numbers := re.findall(rb"[0-9]+", re.sub(rb"#.*", b"", block)))
        }
        hook_vps = {
            int(value)
            for value in re.findall(
                rb"add_to_array\s*=\s*\{\s*state_victory_points\s*=\s*([0-9]+)\s*\}",
                data,
            )
        }
        expected_vps = EXPECTED_STATE_VICTORY_POINTS[state_id]
        if static_vps != expected_vps or hook_vps != expected_vps:
            raise BuildError(
                f"state {state_id} victory-point hook mismatch: "
                f"static={sorted(static_vps)}, hooks={sorted(hook_vps)}, "
                f"expected={sorted(expected_vps)}"
            )


