#20261203_kpopmodder: Preserve validate_port logical id collisions in the legacy public namespace.
def check_logical_ids(result: Validation) -> None:
    before = len(result.errors)

    states: dict[str, list[tuple[str, int]]] = defaultdict(list)
    actual_state_ids: set[int] = set()
    for path in sorted((ROOT / "history/states").glob("*.txt")):
        text = read_utf8(path)
        match = re.search(r"(?m)^[ \t]*id[ \t]*=[ \t]*([0-9]+)", text)
        if not match:
            result.error(f"{relative(path)}: missing state id")
            continue
        identifier = match.group(1)
        actual_state_ids.add(int(identifier))
        states[identifier].append((relative(path), line_number(text, match.start())))
    report_duplicates(result, "state", states)
    if actual_state_ids != EXPECTED_COMPAT_STATE_IDS:
        result.error(
            "history/states: unexpected compat state set; "
            f"missing={sorted(EXPECTED_COMPAT_STATE_IDS - actual_state_ids)} "
            f"extra={sorted(actual_state_ids - EXPECTED_COMPAT_STATE_IDS)}"
        )

    events: dict[str, list[tuple[str, int]]] = defaultdict(list)
    event_kinds = (
        "country_event",
        "news_event",
        "state_event",
        "unit_leader_event",
        "operative_leader_event",
        "border_war_event",
    )
    for path in sorted((ROOT / "events").glob("*.txt")):
        for identifier, line in identified_blocks(path, event_kinds, {0}):
            events[identifier].append((relative(path), line))
    report_duplicates(result, "event", events)

    focuses: dict[str, list[tuple[str, int]]] = defaultdict(list)
    focus_trees: dict[str, list[tuple[str, int]]] = defaultdict(list)
    for path in sorted((ROOT / "common/national_focus").glob("*.txt")):
        for identifier, line in identified_blocks(path, ("focus", "shared_focus"), {0, 1}):
            focuses[identifier].append((relative(path), line))
        for identifier, line in identified_blocks(path, ("focus_tree",), {0}):
            focus_trees[identifier].append((relative(path), line))
    report_duplicates(result, "focus", focuses)
    report_duplicates(result, "focus tree", focus_trees)

    characters: dict[str, list[tuple[str, int]]] = defaultdict(list)
    for path in sorted((ROOT / "common/characters").glob("*.txt")):
        for identifier, line in direct_block_keys(path, "characters", 1):
            characters[identifier].append((relative(path), line))
    report_duplicates(result, "character", characters)

    mios: dict[str, list[tuple[str, int]]] = defaultdict(list)
    mio_root = ROOT / "common/military_industrial_organization/organizations"
    for path in sorted(mio_root.glob("*.txt")):
        for identifier, line in top_level_block_keys(path):
            mios[identifier].append((relative(path), line))
    report_duplicates(result, "MIO", mios)

    achievements: dict[str, list[tuple[str, int]]] = defaultdict(list)
    for path in sorted((ROOT / "common/achievements").glob("*.txt")):
        for identifier, line in top_level_block_keys(path):
            achievements[identifier].append((relative(path), line))
    report_duplicates(result, "achievement", achievements)

    if len(result.errors) == before:
        result.passed(
            "logical IDs: state/event/focus/tree/character/MIO/achievement uniqueness pass"
        )


# [2026-09-22]_kpopmodder: Check the effective registry and MAN consumers, not an isolated token string.
