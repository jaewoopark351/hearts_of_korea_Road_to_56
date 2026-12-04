#20261203_kpopmodder: Preserve check_korean_second_wave royal layout in the legacy public namespace.
def focus_base_positions(focuses: dict[str, Block]) -> dict[str, tuple[float, float]]:
    positions: dict[str, tuple[float, float]] = {}
    visiting: set[str] = set()
    def resolve(identifier: str) -> tuple[float, float]:
        require(identifier in focuses, f"missing royal layout anchor: {identifier}")
        require(identifier not in visiting, f"cyclic royal layout anchor: {identifier}")
        if identifier in positions:
            return positions[identifier]
        visiting.add(identifier)
        block = focuses[identifier]
        anchors = [entry.value for entry in block if entry.key == "relative_position_id"]
        require(len(anchors) <= 1, f"multiple royal layout anchors: {identifier}")
        x, y = float(scalar(block, "x")), float(scalar(block, "y"))
        if anchors:
            parent_x, parent_y = resolve(anchors[0])
            x, y = x + parent_x, y + parent_y
        visiting.remove(identifier)
        positions[identifier] = (x, y)
        return positions[identifier]
    for identifier in focuses:
        resolve(identifier)
    return positions


def check_royal_layout(focuses: dict[str, Block], previous: dict[str, Block]) -> None:
    require(len(focuses) == len(previous) == 460 and list(focuses) == list(previous),
            "royal layout must preserve all 460 IDs and declaration order")
    check_layout(focuses, set(ROYAL_FOCUS_IDS))
    before, positions = focus_base_positions(previous), focus_base_positions(focuses)
    moved = {identifier for identifier in positions if positions[identifier] != before[identifier]}
    require(moved == set(ROYAL_SUPPLY_OFFSETS), f"royal layout moved the wrong focuses: {sorted(moved)}")
    empire_x, empire_y = positions["KOR_empire_of_hwan"]
    root = (empire_x + 6, empire_y + 1)
    for identifier, (x, y) in ROYAL_SUPPLY_OFFSETS.items():
        require(positions[identifier] == (root[0] + x, root[1] + y),
                f"royal supply diamond coordinate changed: {identifier}")
        if identifier != ROYAL_SUPPLY_ROOT:
            require(tuple(entry for entry in focuses[identifier] if entry.key in ("relative_position_id", "x", "y")) ==
                    tuple(entry for entry in previous[identifier] if entry.key in ("relative_position_id", "x", "y")),
                    f"royal supply child-local offset changed: {identifier}")
    for identifier in focuses:
        require(children(focuses[identifier], "offset") == children(previous[identifier], "offset"),
                f"royal update changed a conditional offset: {identifier}")
    offset = parse("x = -101 y = 0 trigger = { AND = { has_game_rule = { rule = obsolete_focus_branches_visibility option = HIDE } has_completed_focus = KOR_urihwangsilsaranghoe } }")
    require(children(focuses[ROYAL_OFFSET_ROOT], "offset") == [offset],
            "royal conditional HIDE/completion contract changed")
    affected = set(ROYAL_REMOVALS) | set(ROYAL_SUPPLY_OFFSETS)
    for identifier in affected:
        ancestors, node = [], identifier
        while True:
            require(node not in ancestors, f"cyclic royal offset inheritance: {identifier}")
            ancestors.append(node)
            anchor = [entry.value for entry in focuses[node] if entry.key == "relative_position_id"]
            if not anchor:
                break
            node = anchor[0]
        require([node for node in ancestors if children(focuses[node], "offset")] == [ROYAL_OFFSET_ROOT],
                f"royal branch must inherit the political offset exactly once: {identifier}")
        # These four static cases model the explicit source condition; they are not UI observations.
        for option, completed, displacement in (("SHOW", False, 0), ("SHOW", True, 0),
                                                ("HIDE", False, 0), ("HIDE", True, -101)):
            shifted = tuple(positions[identifier][axis] + sum(
                float(scalar(item, ("x", "y")[axis])) for node in ancestors for item in children(focuses[node], "offset")
                if option == "HIDE" and completed) for axis in (0, 1))
            require(shifted == (positions[identifier][0] + displacement, positions[identifier][1]),
                    f"royal SHOW/HIDE offset applied early, twice or on SHOW: {identifier}/{option}/{completed}")

#20261010_kpopmodder: Keep the maintained coordinate record tied to the actual port ancestor and reconstructed output.
def check_royal_coordinate_spec(focuses: dict[str, Block], previous: dict[str, Block]) -> None:
    spec = json.loads((ROOT / "docs/data/HOK_KOREAN_ROYAL_LAYOUT_COORDINATES.json").read_text(encoding="utf-8"))
    require(spec["schema_version"] == 1 and spec["status"] == "STATIC_SPEC_RUNTIME_UNPROVEN"
            and spec["source"] == FOCUS_PATH and spec["donor_commit"] == "4d8241e3cd33ebbceaca9650ab36b9891a22b56d"
            and spec["count"] == 460 and spec["absolute_anchors"] == 7 and spec["relative_nodes"] == 453,
            "royal coordinate record identity or inventory changed")
    require(spec["baseline_source_sha256"] == royal_update_lock()["runtime_text"][FOCUS_PATH]["previous_output_sha256"],
            "royal coordinate record has the wrong port ancestor")
    nodes = spec["nodes"]
    require([node["id"] for node in nodes] == list(focuses)
            and [node["declaration_order"] for node in nodes] == list(range(460)),
            "royal coordinate record must retain all IDs in declaration order")
    before, after = focus_base_positions(previous), focus_base_positions(focuses)
    for node in nodes:
        identifier = node["id"]
        for label, documents, positions in (("before", previous, before), ("after", focuses, after)):
            body, record = documents[identifier], node[label]
            anchors = [entry.value for entry in body if entry.key == "relative_position_id"]
            require(record["relative_position_id"] == (anchors[0] if anchors else None)
                    and record["script_xy"] == {"x": float(scalar(body, "x")), "y": float(scalar(body, "y"))}
                    and record["base_absolute"] == dict(zip(("x", "y"), positions[identifier]))
                    and record["prerequisite_groups"] == [[entry.value for entry in relation] for relation in children(body, "prerequisite")],
                    f"royal coordinate record differs from the ordered AST: {identifier}/{label}")
        if identifier in set(ROYAL_REMOVALS) | set(ROYAL_SUPPLY_OFFSETS):
            x, y = after[identifier]
            require(node["conditional_positions"] == {"SHOW": {"x": x, "y": y},
                    "HIDE_INITIAL": {"x": x, "y": y}, "HIDE_ROYAL_COMPLETED": {"x": x - 101, "y": y}},
                    f"royal coordinate record misstates conditional political movement: {identifier}")



#20261010_kpopmodder: Verify the new source delta and every unchanged field against an independent ordered-AST ancestor.
