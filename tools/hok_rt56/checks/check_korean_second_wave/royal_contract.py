#20261203_kpopmodder: Preserve check_korean_second_wave royal contract in the legacy public namespace.
def check_royal_update(groups: dict[str, dict[str, Block]]) -> None:
    lock = royal_update_lock()
    require((lock["source_commit"], lock["base_commit"]) == (
        "4d8241e3cd33ebbceaca9650ab36b9891a22b56d", "af6fccf2248311c01565c796555ed334ec685015"),
        "unreviewed royal update source revision")
    require(set(lock["runtime_text"]) == {FOCUS_PATH, ROYAL_IDEA_PATH}, "royal runtime allowlist changed")
    for relative, record in lock["runtime_text"].items():
        base = parse(subprocess.check_output(git_command() + ["cat-file", "blob", record["base_blob"]]).decode("utf-8-sig"))
        source = parse(subprocess.check_output(git_command() + ["cat-file", "blob", record["blob"]]).decode("utf-8-sig"))
        identifiers = {edit["id"] for edit in record["edits"]}
        if relative == FOCUS_PATH:
            require(identifiers == ROYAL_FOCUS_IDS, "royal source focus edit inventory changed")
            tree = tuple(Entry(entry.key, entry.op, royal_focus_contract(entry.value))
                         if entry.key == "focus" and isinstance(entry.value, tuple) else entry
                         for entry in one(base, "focus_tree"))
            expected = replace_entry(base, ("focus_tree",), tree)
        else:
            require(identifiers == set(ROYAL_COURIER_IDEAS), "royal source idea edit inventory changed")
            country = tuple(Entry(entry.key, entry.op, royal_idea_contract(entry.key, entry.value))
                            if isinstance(entry.value, tuple) else entry for entry in one(one(base, "ideas"), "country"))
            expected = replace_entry(base, ("ideas", "country"), country)
        require(source == expected, f"royal donor update changed an unreviewed field or declaration order: {relative}")
    require(len(ROYAL_REMOVALS) == 14 and sum(map(len, ROYAL_REMOVALS.values())) == 16,
            "royal update must remove exactly sixteen completion gates in fourteen focuses")
    focuses = groups["focus"]
    previous = focus_blocks(expected_script(FOCUS_PATH, royal_update=False))
    require(list(focuses) == list(previous), "royal update changed focus IDs or declaration order")
    changed = {identifier for identifier in focuses if focuses[identifier] != previous[identifier]}
    require(changed == ROYAL_FOCUS_IDS, f"royal update changed the wrong focuses: {sorted(changed)}")
    for identifier, block in focuses.items():
        require(block == royal_focus_contract(previous[identifier]),
                f"royal update changed rewards, timing, AI, lifecycle, geography or unrelated fields: {identifier}")
        if identifier in ROYAL_AM_IDS:
            require(one(block, "available") == parse("original_tag = KOR has_government = neutrality has_civil_war = no"),
                    f"royal original-tag, neutrality or civil-war gate changed: {identifier}")
        if identifier in ROYAL_H2_IDS:
            require(one(block, "available") == parse("original_tag = KOR has_civil_war = no is_subject = no") +
                    (Entry("OR", "=", one(one(previous[identifier], "available"), "OR")),),
                    f"royal subject, civil-war or whole-region stronghold gate changed: {identifier}")
        if identifier != ROYAL_SUPPLY_ROOT:
            require(children(block, "prerequisite") == children(previous[identifier], "prerequisite"),
                    f"royal internal prerequisite or AND grouping changed: {identifier}")
    check_royal_layout(focuses, previous)
    check_royal_coordinate_spec(focuses, previous)
    previous_ideas = named(one(one(expected_script(ROYAL_IDEA_PATH, royal_update=False), "ideas"), "country"))
    changed_ideas = {identifier for identifier, block in previous_ideas.items() if groups["idea"][identifier] != block}
    require(changed_ideas == set(ROYAL_COURIER_IDEAS), "royal update changed an unrelated national spirit")
    for identifier, block in previous_ideas.items():
        require(groups["idea"][identifier] == royal_idea_contract(identifier, block),
                f"royal idea modifiers, tiers, ownership or unrelated cancellation changed: {identifier}")
    for identifier, reward in zip(ROYAL_COURIER_IDEAS, (
        "initiative_factor = 0.10 army_speed_factor = 0.05",
        "initiative_factor = 0.15 army_speed_factor = 0.10",
    )):
        idea = groups["idea"][identifier]
        require(not any(entry.key == "cancel" for entry in idea) and one(idea, "modifier") == parse(reward),
                f"royal acquired courier tier cancels or has incorrect modifiers: {identifier}")



