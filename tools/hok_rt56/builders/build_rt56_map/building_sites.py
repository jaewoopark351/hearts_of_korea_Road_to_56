#20261203_kpopmodder: Preserve build_rt56_map building sites in the legacy public namespace.
def split_lines(data: bytes) -> list[bytes]:
    return data.replace(b"\r\n", b"\n").split(b"\n")


def join_rt_lines(lines: list[bytes], final_newline: bool) -> bytes:
    result = b"\r\n".join(lines)
    if final_newline:
        result += b"\r\n"
    return result


def first_semicolon_id(line: bytes) -> int | None:
    match = re.match(rb"\s*([0-9]+);", line)
    return int(match.group(1)) if match else None


def sample_building_province(
    line: bytes,
    provinces_bmp: bytes,
    rgb_to_province: dict[tuple[int, int, int], int],
    bmp_meta: tuple[int, int, int, int, int],
) -> tuple[list[bytes], int]:
    fields = line.split(b";")
    if len(fields) != 7:
        raise BuildError(f"malformed building-position row: {line!r}")
    pixel_offset, width, height, _, row_stride = bmp_meta
    x = int(Decimal(fields[2].decode()).to_integral_value(rounding=ROUND_FLOOR))
    z = int(Decimal(fields[4].decode()).to_integral_value(rounding=ROUND_FLOOR))
    if not 0 <= x < width or not 0 <= z < abs(height):
        raise BuildError(f"building coordinate outside map: {line!r}")
    offset = pixel_offset + z * row_stride + x * 3
    blue, green, red = provinces_bmp[offset : offset + 3]
    sampled_province = rgb_to_province.get((red, green, blue))
    if sampled_province is None:
        raise BuildError(f"building coordinate samples an undefined colour: {line!r}")
    return fields, sampled_province


def coastal_without_naval_base_spawn(
    lines: list[bytes],
    provinces_bmp: bytes,
    definition: bytes,
) -> set[int]:
    definition_rows = parse_definition(definition)
    rgb_to_province = {
        (row[0], row[1], row[2]): province_id for province_id, row in definition_rows.items()
    }
    bmp_meta = bmp_metadata(provinces_bmp)
    coastal_land = {
        province_id
        for province_id, row in definition_rows.items()
        if province_id != 0 and row[3][4] == b"land" and row[3][5] == b"true"
    }
    covered: set[int] = set()
    for line in lines:
        fields = line.split(b";")
        if len(fields) != 7:
            raise BuildError(f"malformed building-position row: {line!r}")
        if fields[1] != b"naval_base_spawn":
            continue
        _, sampled_province = sample_building_province(
            line, provinces_bmp, rgb_to_province, bmp_meta
        )
        covered.add(sampled_province)
    return coastal_land - covered


def states_without_building_site(
    lines: list[bytes], state_ids: set[int], site_type: bytes
) -> set[int]:
    covered: set[int] = set()
    for line in lines:
        fields = line.split(b";")
        if len(fields) != 7:
            raise BuildError(f"malformed building-position row: {line!r}")
        if fields[1] == site_type:
            covered.add(int(fields[0]))
    return state_ids - covered


#20261001_kpopmodder: Reject both missing and duplicate airbase sites in the ten Korean target states.
def validate_korean_air_base_sites(lines: list[bytes]) -> None:
    counts: Counter[int] = Counter()
    for line in lines:
        fields = line.split(b";")
        if len(fields) != 7:
            raise BuildError(f"malformed building-position row: {line!r}")
        if fields[1] == b"air_base":
            counts[int(fields[0])] += 1
    invalid = {state: counts[state] for state in sorted(BUILDING_TARGET_STATES) if counts[state] != 1}
    if invalid:
        raise BuildError(f"expected exactly one air_base site per Korean target state: {invalid}")


#20261011_kpopmodder: Reject missing, duplicate or off-land rocket positions in the mainland states.
def validate_korean_rocket_sites(
    lines: list[bytes], provinces_bmp: bytes, definition: bytes,
    province_state: dict[int, int],
) -> None:
    definition_rows = parse_definition(definition)
    rgb_to_province = {
        (row[0], row[1], row[2]): province for province, row in definition_rows.items()
    }
    bmp_meta = bmp_metadata(provinces_bmp)
    counts: Counter[int] = Counter()
    for line in lines:
        fields = line.split(b";")
        if len(fields) != 7:
            raise BuildError(f"malformed building-position row: {line!r}")
        state = int(fields[0])
        if fields[1] != b"rocket_site_spawn" or state not in KOREAN_MAINLAND_STATES:
            continue
        counts[state] += 1
        _, province = sample_building_province(line, provinces_bmp, rgb_to_province, bmp_meta)
        if province_state.get(province) != state or definition_rows[province][3][4] != b"land":
            raise BuildError(f"rocket site does not lie on land in target state {state}: {line!r}")
    invalid = {state: counts[state] for state in sorted(KOREAN_MAINLAND_STATES) if counts[state] != 1}
    if invalid:
        raise BuildError(f"expected exactly one rocket site per Korean mainland state: {invalid}")


def effective_province_states(state_outputs: dict[str, bytes]) -> dict[int, int]:
    states: dict[int, set[int]] = {}
    for path in (RT56_ROOT / "history/states").glob("*.txt"):
        state_id, provinces = parse_state(path.read_bytes(), str(path))
        states[state_id] = provinces
    for relative, data in state_outputs.items():
        state_id, provinces = parse_state(data, relative)
        states[state_id] = provinces
    return {province: state_id for state_id, provinces in states.items() for province in provinces}


