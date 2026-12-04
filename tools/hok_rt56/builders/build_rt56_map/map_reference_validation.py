#20261203_kpopmodder: Preserve build_rt56_map map reference validation in the legacy public namespace.
def validate_map_references(outputs: dict[str, bytes]) -> None:
    definition_rows = parse_definition(outputs["map/definition.csv"])
    province_ids = set(definition_rows)

    for line in normalized_nonempty_lines(outputs["map/railways.txt"]):
        values = [int(value) for value in re.findall(rb"[0-9]+", line)]
        if len(values) < 2 or values[1] != len(values) - 2:
            raise BuildError(f"malformed railway row: {line!r}")
        bad = [value for value in values[2:] if value not in province_ids]
        if bad:
            raise BuildError(f"undefined railway provinces {bad}: {line!r}")

    for line in normalized_nonempty_lines(outputs["map/supply_nodes.txt"]):
        values = [int(value) for value in re.findall(rb"[0-9]+", line)]
        if len(values) != 2 or values[1] not in province_ids:
            raise BuildError(f"malformed or undefined supply-node row: {line!r}")

    for line in normalized_nonempty_lines(outputs["map/unitstacks.txt"]):
        province_id = first_semicolon_id(line)
        if province_id not in province_ids:
            raise BuildError(f"undefined unit-stack province {province_id}: {line!r}")


#20261011_kpopmodder: A placement-only rebuild validates all companions without regenerating the unrelated railway network.
