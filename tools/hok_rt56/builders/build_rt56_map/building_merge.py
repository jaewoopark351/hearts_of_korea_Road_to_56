#20261203_kpopmodder: Preserve build_rt56_map building merge in the legacy public namespace.
def build_buildings(
    provinces_bmp: bytes,
    definition: bytes,
    state_outputs: dict[str, bytes],
) -> bytes:
    rt_data = (RT56_ROOT / "map/buildings.txt").read_bytes()
    donor_data = (HOK_ROOT / "map/buildings.txt").read_bytes()
    vanilla_data = (VANILLA_ROOT / "map/buildings.txt").read_bytes()
    rt_lines = normalized_nonempty_lines(rt_data)
    donor_lines = normalized_nonempty_lines(donor_data)
    vanilla_lines = normalized_nonempty_lines(vanilla_data)

    donor_old_states = set(HOK_STATE_SOURCES)
    donor_state_by_rest: dict[bytes, int] = {}
    for line in donor_lines:
        old_state = first_semicolon_id(line)
        if old_state not in donor_old_states:
            continue
        rest = line.split(b";", 1)[1]
        target_state = STATE_ID_MAP.get(old_state, old_state)
        previous = donor_state_by_rest.setdefault(rest, target_state)
        if previous != target_state:
            raise BuildError(f"ambiguous HOK building placement: {rest!r}")

    province_state = effective_province_states(state_outputs)
    definition_rows = parse_definition(definition)
    rgb_to_province = {
        (row[0], row[1], row[2]): province_id for province_id, row in definition_rows.items()
    }
    bmp_meta = bmp_metadata(provinces_bmp)

    rebased: list[bytes] = []
    reclassified = 0
    for line in rt_lines:
        fields, sampled_province = sample_building_province(
            line, provinces_bmp, rgb_to_province, bmp_meta
        )
        old_state = int(fields[0])
        sampled_state = province_state.get(sampled_province)
        geographic_target = sampled_state if sampled_state in BUILDING_TARGET_STATES else None
        linked_target = None
        if fields[1] == b"floating_harbor" and fields[6] != b"0":
            linked_state = province_state.get(int(fields[6]))
            if linked_state in BUILDING_TARGET_STATES:
                linked_target = linked_state
        donor_target = donor_state_by_rest.get(line.split(b";", 1)[1])
        candidates = {value for value in (linked_target, geographic_target, donor_target) if value is not None}
        if len(candidates) > 1:
            raise BuildError(
                f"building reclassification disagreement: linked={linked_target}, "
                f"bitmap={geographic_target}, donor={donor_target}, row={line!r}"
            )
        target_state = linked_target or geographic_target or donor_target
        if target_state is not None and target_state != old_state:
            fields[0] = str(target_state).encode()
            line = b";".join(fields)
            reclassified += 1
        rebased.append(line)
    if reclassified != 150:
        raise BuildError(f"expected 150 RT56 building rows to be reclassified, found {reclassified}")

    remaining_vanilla = Counter(line.split(b";", 1)[1] for line in vanilla_lines)
    additions: list[bytes] = []
    for line in donor_lines:
        rest = line.split(b";", 1)[1]
        if remaining_vanilla[rest]:
            remaining_vanilla[rest] -= 1
            continue
        old_state, remainder = line.split(b";", 1)
        new_state = STATE_ID_MAP.get(int(old_state), int(old_state))
        addition = str(new_state).encode() + b";" + remainder
        additions.append(replace_numeric_tokens(addition, PROVINCE_ID_MAP))
    if len(additions) != 21:
        raise BuildError(f"expected 21 HOK-only building rows, found {len(additions)}")

    donor_counts = Counter(donor_lines)
    #20261001_kpopmodder: Remove only the two audited RT56 sites after verifying their unique HOK replacements and target states.
    rt_counts = Counter(rt_lines)
    for rt_source, donor_source, target_state in KOREAN_AIR_BASE_SITE_OVERRIDES:
        if rt_counts[rt_source] != 1 or donor_counts[donor_source] != 1:
            raise BuildError(f"airbase override source rows are no longer unique: {rt_source!r}, {donor_source!r}")
        donor_state, donor_remainder = donor_source.split(b";", 1)
        if STATE_ID_MAP.get(int(donor_state), int(donor_state)) != target_state:
            raise BuildError(f"airbase override target migration changed: {donor_source!r}")
        rt_rebased = str(target_state).encode() + b";" + rt_source.split(b";", 1)[1]
        donor_rebased = replace_numeric_tokens(
            str(target_state).encode() + b";" + donor_remainder, PROVINCE_ID_MAP
        )
        if rebased.count(rt_rebased) != 1 or additions.count(donor_rebased) != 1:
            raise BuildError(f"airbase override merge rows are no longer unique: {rt_rebased!r}, {donor_rebased!r}")
        for site in (rt_rebased, donor_rebased):
            _, sampled_province = sample_building_province(
                site, provinces_bmp, rgb_to_province, bmp_meta
            )
            if province_state.get(sampled_province) != target_state or definition_rows[sampled_province][3][4] != b"land":
                raise BuildError(f"airbase override does not lie in target state {target_state}: {site!r}")
        rebased.remove(rt_rebased)

    vanilla_rest_counts = Counter(line.split(b";", 1)[1] for line in vanilla_lines)
    rt_rest_counts = Counter(line.split(b";", 1)[1] for line in rt_lines)
    topology_restorations: list[bytes] = []
    restored_provinces: set[int] = set()
    for source_line, expected_province in REQUIRED_KOREAN_COASTAL_SPAWN_ROWS:
        if donor_counts[source_line] != 1:
            raise BuildError(
                f"expected one pinned HOK coastal spawn row, found {donor_counts[source_line]}: "
                f"{source_line!r}"
            )
        old_state, remainder = source_line.split(b";", 1)
        if vanilla_rest_counts[remainder] != 1:
            raise BuildError(
                f"pinned HOK coastal spawn is no longer uniquely vanilla-identical: {source_line!r}"
            )
        if rt_rest_counts[remainder]:
            raise BuildError(f"RT56 now owns the required coastal spawn row: {source_line!r}")
        new_state = STATE_ID_MAP.get(int(old_state), int(old_state))
        restoration = replace_numeric_tokens(
            str(new_state).encode() + b";" + remainder, PROVINCE_ID_MAP
        )
        fields, sampled_province = sample_building_province(
            restoration, provinces_bmp, rgb_to_province, bmp_meta
        )
        if sampled_province != expected_province:
            raise BuildError(
                f"coastal spawn moved from expected province {expected_province} to "
                f"{sampled_province}: {restoration!r}"
            )
        sampled_state = province_state.get(sampled_province)
        if sampled_state != new_state:
            raise BuildError(
                f"coastal spawn state mismatch: row={new_state}, sampled={sampled_state}, "
                f"province={sampled_province}"
            )
        definition_fields = definition_rows[sampled_province][3]
        if definition_fields[4] != b"land" or definition_fields[5] != b"true":
            raise BuildError(
                f"required coastal spawn province is not coastal land: {sampled_province}"
            )
        linked_province = int(fields[6])
        linked_definition = definition_rows.get(linked_province)
        if linked_definition is None or linked_definition[3][4] != b"sea":
            raise BuildError(
                f"required coastal spawn has invalid sea link {linked_province}: {restoration!r}"
            )
        topology_restorations.append(restoration)
        restored_provinces.add(sampled_province)
    expected_restored = {province for _, province in REQUIRED_KOREAN_COASTAL_SPAWN_ROWS}
    if restored_provinces != expected_restored or len(topology_restorations) != 7:
        raise BuildError(
            f"expected seven Korean coastal spawn restorations {sorted(expected_restored)}, "
            f"found {sorted(restored_provinces)}"
        )

    state_site_restorations: list[bytes] = []
    restored_sites: set[tuple[int, bytes]] = set()
    for source_line, expected_province in REQUIRED_KOREAN_STATE_SITE_ROWS:
        if donor_counts[source_line] != 1:
            raise BuildError(
                f"expected one pinned HOK state site row, found {donor_counts[source_line]}: "
                f"{source_line!r}"
            )
        old_state, remainder = source_line.split(b";", 1)
        if vanilla_rest_counts[remainder] != 1:
            raise BuildError(
                f"pinned HOK state site is no longer uniquely vanilla-identical: {source_line!r}"
            )
        if rt_rest_counts[remainder]:
            raise BuildError(f"RT56 now owns the required state site row: {source_line!r}")
        new_state = STATE_ID_MAP.get(int(old_state), int(old_state))
        restoration = replace_numeric_tokens(
            str(new_state).encode() + b";" + remainder, PROVINCE_ID_MAP
        )
        fields, sampled_province = sample_building_province(
            restoration, provinces_bmp, rgb_to_province, bmp_meta
        )
        site_type = fields[1]
        if site_type not in REQUIRED_STATE_SITE_TYPES or fields[6] != b"0":
            raise BuildError(f"invalid required state site row: {restoration!r}")
        if sampled_province != expected_province:
            raise BuildError(
                f"state site moved from expected province {expected_province} to "
                f"{sampled_province}: {restoration!r}"
            )
        sampled_state = province_state.get(sampled_province)
        if sampled_state != new_state:
            raise BuildError(
                f"state site mismatch: row={new_state}, sampled={sampled_state}, "
                f"province={sampled_province}"
            )
        if definition_rows[sampled_province][3][4] != b"land":
            raise BuildError(
                f"required state site province is not land: {sampled_province}"
            )
        state_site_restorations.append(restoration)
        restored_sites.add((new_state, site_type))
    #20261011_kpopmodder: Include the reviewed Hamgyong restoration alongside the three existing sites.
    expected_sites = {(917, b"air_base"), (919, b"air_base"), (919, b"rocket_site_spawn"), (918, b"rocket_site_spawn")}
    if restored_sites != expected_sites or len(state_site_restorations) != 4:
        raise BuildError(
            f"expected Korean state site restorations {sorted(expected_sites)!r}, "
            f"found {sorted(restored_sites)!r}"
        )

    #20261011_kpopmodder: Fail closed on exact source, migration or sampled-province drift before excluding any host site.
    for rt_sources, donor_source, target_state, donor_province in KOREAN_ROCKET_SITE_OVERRIDES:
        donor_state, donor_remainder = donor_source.split(b";", 1)
        if donor_counts[donor_source] != 1 or sum(
            line.startswith(donor_state + b";rocket_site_spawn;") for line in donor_lines
        ) != 1:
            raise BuildError(f"rocket override HOK source is no longer unique: {donor_source!r}")
        if STATE_ID_MAP.get(int(donor_state), int(donor_state)) != target_state:
            raise BuildError(f"rocket override target migration changed: {donor_source!r}")
        donor_rebased = replace_numeric_tokens(
            str(target_state).encode() + b";" + donor_remainder, PROVINCE_ID_MAP
        )
        if (rebased + additions + state_site_restorations).count(donor_rebased) != 1:
            raise BuildError(f"rocket override HOK merge row is not unique: {donor_rebased!r}")
        _, sampled = sample_building_province(donor_rebased, provinces_bmp, rgb_to_province, bmp_meta)
        if sampled != donor_province or province_state.get(sampled) != target_state or definition_rows[sampled][3][4] != b"land":
            raise BuildError(f"rocket override HOK site moved from province {donor_province} in state {target_state}")
        for rt_source, expected_province in rt_sources:
            if rt_counts[rt_source] != 1:
                raise BuildError(f"rocket override RT56 source is no longer unique: {rt_source!r}")
            rt_rebased = str(target_state).encode() + b";" + rt_source.split(b";", 1)[1]
            if rebased.count(rt_rebased) != 1:
                raise BuildError(f"rocket override RT56 merge row is no longer unique: {rt_rebased!r}")
            _, sampled = sample_building_province(rt_rebased, provinces_bmp, rgb_to_province, bmp_meta)
            if sampled != expected_province or province_state.get(sampled) != target_state or definition_rows[sampled][3][4] != b"land":
                raise BuildError(f"rocket override RT56 site moved from province {expected_province} in state {target_state}")
            rebased.remove(rt_rebased)

    existing = Counter(rebased)
    restored_rows = topology_restorations + state_site_restorations
    duplicates = [line for line in additions + restored_rows if existing[line]]
    if duplicates:
        raise BuildError(f"HOK building rows already exist in RT56: {duplicates[:5]!r}")
    if len(set(additions + restored_rows)) != len(additions) + len(restored_rows):
        raise BuildError("duplicate HOK building rows in merged additions")
    merged = rebased + additions + restored_rows
    # [2026-09-22]_kpopmodder: Reviewed RT56 has 71863 rows; retain 21 HOK and 10 restored sites.
    #20261001_kpopmodder: Two superseded RT56 airbase sites are replaced by the retained HOK additions.
    #20261011_kpopmodder: Exclude three RT56 rocket rows and restore one HOK row; preserve all other placements.
    if len(merged) != 71890:
        raise BuildError(f"expected 71890 merged building rows, found {len(merged)}")
    validate_korean_air_base_sites(merged)
    validate_korean_rocket_sites(merged, provinces_bmp, definition, province_state)

    rt_missing = coastal_without_naval_base_spawn(
        rt_lines,
        (RT56_ROOT / "map/provinces.bmp").read_bytes(),
        (RT56_ROOT / "map/definition.csv").read_bytes(),
    )
    if rt_missing != EXPECTED_RT56_COASTAL_WITHOUT_SPAWN:
        raise BuildError(
            f"RT56 coastal-spawn baseline changed: expected "
            f"{sorted(EXPECTED_RT56_COASTAL_WITHOUT_SPAWN)}, found {sorted(rt_missing)}"
        )
    merged_missing = coastal_without_naval_base_spawn(merged, provinces_bmp, definition)
    if merged_missing != rt_missing:
        raise BuildError(
            f"merged coastal-spawn coverage differs from RT56: "
            f"new missing={sorted(merged_missing - rt_missing)}, "
            f"unexpectedly covered={sorted(rt_missing - merged_missing)}"
        )

    rt_state_ids = set(effective_province_states({}).values())
    merged_state_ids = set(province_state.values())
    for site_type in REQUIRED_STATE_SITE_TYPES:
        rt_site_missing = states_without_building_site(rt_lines, rt_state_ids, site_type)
        if rt_site_missing:
            raise BuildError(
                f"RT56 {site_type.decode()} site baseline changed: "
                f"missing={sorted(rt_site_missing)}"
            )
        merged_site_missing = states_without_building_site(merged, merged_state_ids, site_type)
        if merged_site_missing:
            raise BuildError(
                f"merged states lack {site_type.decode()} sites: "
                f"missing={sorted(merged_site_missing)}"
            )
    return join_rt_lines(merged, final_newline=False)


