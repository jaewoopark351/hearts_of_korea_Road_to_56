#20261203_kpopmodder: Preserve check_korean_second_wave royal mutation checks in the legacy public namespace.
def royal_mutation_checks(groups, rejects, focus_mutation) -> None:
    #20261010_kpopmodder: Exercise newly early access, acquired-spirit persistence and the relocated four-node supply diamond.
    previous = focus_blocks(expected_script(FOCUS_PATH, royal_update=False))
    for identifier, removed in ROYAL_REMOVALS.items():
        retained = focus_mutation(identifier, lambda body, removed=removed: replace_entry(
            body, ("available",), one(body, "available") + tuple(Entry("has_completed_focus", "=", value) for value in removed)))
        rejects(f"royal obsolete gates restored: {identifier}", lambda retained=retained: check_royal_update(collect(retained)))
    for identifier, guard in (
        (ROYAL_AM_IDS[0], "original_tag"), (ROYAL_AM_IDS[0], "has_government"), (ROYAL_AM_IDS[0], "has_civil_war"),
        (ROYAL_H2_IDS[0], "original_tag"), (ROYAL_H2_IDS[0], "has_civil_war"), (ROYAL_H2_IDS[0], "is_subject"),
    ):
        relaxed = focus_mutation(identifier, lambda body, guard=guard: replace_entry(
            body, ("available",), tuple(entry for entry in one(body, "available") if entry.key != guard)))
        rejects(f"royal retained guard removed: {identifier}/{guard}", lambda relaxed=relaxed: check_royal_update(collect(relaxed)))
    fragment = focus_mutation(ROYAL_H2_IDS[0], lambda body: replace_entry(body, ("available", "OR"),
                              parse("AND = { owns_state = 941 has_full_control_of_state = 941 }")))
    rejects("royal split-region fragment accepted", lambda: check_royal_update(collect(fragment)))
    for identifier in ROYAL_COURIER_IDEAS:
        body = groups["idea"][identifier]
        restored = {**groups, "idea": {**groups["idea"], identifier: body + parse("cancel = { NOT = { has_completed_focus = KOR_empire_of_hwan } }")}}
        rejects(f"royal acquired courier cancels: {identifier}", lambda restored=restored: check_royal_update(restored))
        weak = {**groups, "idea": {**groups["idea"], identifier: replace_entry(body, ("modifier",), parse("initiative_factor = 0.01 army_speed_factor = 0.01"))}}
        rejects(f"royal courier modifier drift: {identifier}", lambda weak=weak: check_royal_update(weak))
    other = next(identifier for identifier, body in named(one(one(expected_script(ROYAL_IDEA_PATH, royal_update=False), "ideas"), "country")).items()
                 if identifier not in ROYAL_COURIER_IDEAS and children(body, "cancel"))
    lost_cancel = {**groups, "idea": {**groups["idea"], other: replace_entry(groups["idea"][other], ("cancel",), None)}}
    rejects("royal unrelated spirit cancellation removed", lambda: check_royal_update(lost_cancel))
    for identifier in ("HOK_KOR_am_mobilization_review", "HOK_KOR_hw_supply_returns", "HOK_KOR_hw_relay_exercises"):
        body = groups["focus"][identifier]
        parents = children(body, "prerequisite")
        collapsed = focus_mutation(identifier, lambda body, parents=parents: tuple(entry for entry in body if entry.key != "prerequisite") +
                                  (Entry("prerequisite", "=", tuple(item for parent in parents for item in parent)),))
        rejects(f"royal internal AND collapsed: {identifier}", lambda collapsed=collapsed: check_royal_update(collect(collapsed)))
    stacked = focus_mutation("HOK_KOR_hw_relay_exercises", lambda body: replace_entry(body, ("completion_reward",), parse("add_ideas = HOK_KOR_hw_courier_service_2")))
    rejects("royal courier upgrade retains lower tier", lambda: check_royal_update(collect(stacked)))
    old_parent = focus_mutation(ROYAL_SUPPLY_ROOT, lambda body: replace_entry(body, ("prerequisite",), parse("focus = KOR_return_of_the_king")))
    rejects("royal supply parent remains at king return", lambda: check_royal_update(collect(old_parent)))
    layout_changes = (
        ("root horizontal shift", ROYAL_SUPPLY_ROOT, ("x",), "7"),
        ("root vertical shift", ROYAL_SUPPLY_ROOT, ("y",), "2"),
        ("child local shift", "HOK_KOR_hw_provision_accounts", ("x",), "-2"),
        ("unrelated focus shift", ROYAL_AM_IDS[0], ("x",), "5"),
        ("cyclic root anchor", ROYAL_SUPPLY_ROOT, ("relative_position_id",), ROYAL_SUPPLY_ROOT),
        ("forward cyclic anchor", ROYAL_SUPPLY_ROOT, ("relative_position_id",), "HOK_KOR_hw_supply_returns"),
        ("missing anchor", ROYAL_SUPPLY_ROOT, ("relative_position_id",), "hok_rt56_missing_royal_anchor"),
        ("offset before royal completion", ROYAL_OFFSET_ROOT, ("offset", "trigger"), parse("always = yes")),
        ("offset applies on SHOW", ROYAL_OFFSET_ROOT, ("offset", "trigger"), parse("has_game_rule = { rule = obsolete_focus_branches_visibility option = SHOW }")),
    )
    for label, identifier, location, value in layout_changes:
        altered = focus_mutation(identifier, lambda body, location=location, value=value: replace_entry(body, location, value))
        rejects(f"royal layout {label}", lambda altered=altered: check_royal_layout(collect(altered)["focus"], previous))
    doubled = focus_mutation(ROYAL_SUPPLY_ROOT, lambda body: body + parse("offset = { x = -101 y = 0 trigger = { always = yes } }"))
    rejects("royal political offset inherited twice", lambda: check_royal_layout(collect(doubled)["focus"], previous))


def run_royal_self_tests() -> None:
    #20261010_kpopmodder: Keep focused royal/prerequisite evidence available without weakening unrelated historical descriptor assertions.
    current, expected = documents()
    compare_documents(current, expected)
    groups = collect(current)
    check_inventory(groups)
    check_regional_gates(groups)
    check_focus_prerequisite_update(groups)
    check_royal_update(groups)
    caught = []
    def rejects(label, action):
        try:
            action()
        except (ValueError, KeyError, StopIteration):
            caught.append(label)
        else:
            raise ValueError(f"royal/prerequisite mutation was not detected: {label}")
    def focus_mutation(identifier, transform):
        tree = one(current[FOCUS_PATH], "focus_tree")
        modified = tuple(Entry(entry.key, entry.op, transform(entry.value))
                         if entry.key == "focus" and scalar(entry.value, "id") == identifier else entry for entry in tree)
        return {**current, FOCUS_PATH: replace_entry(current[FOCUS_PATH], ("focus_tree",), modified)}
    prerequisite_mutation_checks(groups, rejects, focus_mutation)
    royal_mutation_checks(groups, rejects, focus_mutation)
    print(f"PASS royal/prerequisite mutation self-test: {len(caught)} regressions rejected; current immutable-source fixture accepted; no production writes")
    print("SCOPED STATIC ONLY: historical descriptor/material/prose assertions remain enforced by --check and --self-test; no UI, progression, AI, save or multiplayer proof.")



