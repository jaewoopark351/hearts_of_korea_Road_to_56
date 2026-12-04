#20261203_kpopmodder: Preserve build_rt56_map province definitions in the legacy public namespace.
def replace_numeric_tokens(data: bytes, mapping: dict[int, int]) -> bytes:
    result = data
    for old, new in sorted(mapping.items(), reverse=True):
        pattern = rb"(?<![0-9])" + str(old).encode() + rb"(?![0-9])"
        result = re.sub(pattern, str(new).encode(), result)
    return result


def parse_definition(data: bytes) -> dict[int, tuple[int, int, int, tuple[bytes, ...]]]:
    rows: dict[int, tuple[int, int, int, tuple[bytes, ...]]] = {}
    for raw_line in data.splitlines():
        if not raw_line.strip():
            continue
        fields = tuple(part.strip() for part in raw_line.split(b";"))
        if len(fields) < 8:
            raise BuildError(f"malformed definition row: {raw_line!r}")
        province_id = int(fields[0])
        if province_id in rows:
            raise BuildError(f"duplicate province ID {province_id}")
        rows[province_id] = (int(fields[1]), int(fields[2]), int(fields[3]), fields)
    return rows


def build_definition() -> bytes:
    rt_data = (RT56_ROOT / "map/definition.csv").read_bytes()
    hok_data = (HOK_ROOT / "map/definition.csv").read_bytes()
    rt_rows = parse_definition(rt_data)
    hok_rows = parse_definition(hok_data)

    expected_old = set(PROVINCE_ID_MAP)
    if not expected_old.issubset(hok_rows):
        raise BuildError("HOK custom province rows are incomplete")
    if set(PROVINCE_ID_MAP.values()) & set(rt_rows):
        raise BuildError("allocated province IDs are no longer free in RT56")

    rt_rgb = {(row[0], row[1], row[2]): province_id for province_id, row in rt_rows.items()}
    custom_rgb: set[tuple[int, int, int]] = set()
    additions: list[bytes] = []
    for old_id, new_id in PROVINCE_ID_MAP.items():
        red, green, blue, fields = hok_rows[old_id]
        rgb = (red, green, blue)
        if rgb in rt_rgb:
            raise BuildError(
                f"HOK RGB {rgb} for province {old_id} conflicts with RT56 province {rt_rgb[rgb]}"
            )
        if rgb in custom_rgb:
            raise BuildError(f"duplicate HOK custom RGB {rgb}")
        custom_rgb.add(rgb)
        additions.append(b";".join((str(new_id).encode(),) + fields[1:]))

    rebased_rows: list[bytes] = []
    changed_coastal: set[int] = set()
    for line in rt_data.splitlines():
        fields = line.split(b";")
        province_id = int(fields[0])
        if province_id in COASTAL_FALSE_PROVINCES:
            if fields[5].strip() != b"true":
                raise BuildError(
                    f"RT56 province {province_id} no longer has the expected coastal=true baseline"
                )
            fields[5] = b"false"
            line = b";".join(fields)
            changed_coastal.add(province_id)
        rebased_rows.append(line)
    if changed_coastal != COASTAL_FALSE_PROVINCES:
        raise BuildError(f"failed to update coastal provinces: {changed_coastal}")

    return b"\r\n".join(rebased_rows + additions) + b"\r\n"


