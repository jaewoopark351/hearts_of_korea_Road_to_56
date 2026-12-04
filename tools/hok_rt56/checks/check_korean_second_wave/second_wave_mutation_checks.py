#20261203_kpopmodder: Preserve check_korean_second_wave second wave mutation checks in the legacy public namespace.
def run_self_tests() -> None:
    # [2026-09-23]_kpopmodder: Inject bounded in-memory faults against immutable-source expectations; never mutate production files.
    current, expected = documents()
    compare_documents(current, expected)
    groups = collect(current)
    added = check_inventory(groups)
    check_projects(groups)
    check_material_cycle(groups)
    check_focus_prerequisite_update(groups)
    check_royal_update(groups)
    check_prose_update()
    caught = []

    def rejects(label, action):
        try:
            action()
        except (ValueError, KeyError, StopIteration):
            caught.append(label)
        else:
            raise ValueError(f"second-wave mutation was not detected: {label}")

    def focus_mutation(identifier, transform):
        tree = one(current[FOCUS_PATH], "focus_tree")
        modified = tuple(Entry(entry.key, entry.op, transform(entry.value)) if entry.key == "focus" and scalar(entry.value, "id") == identifier else entry for entry in tree)
        return {**current, FOCUS_PATH: replace_entry(current[FOCUS_PATH], ("focus_tree",), modified)}

    prerequisite_mutation_checks(groups, rejects, focus_mutation)
    royal_mutation_checks(groups, rejects, focus_mutation)

    and_focus = next(identifier for identifier in added if len(children(groups["focus"][identifier], "prerequisite")) == 2)
    first_parent = children(groups["focus"][and_focus], "prerequisite")[0]
    dropped = focus_mutation(and_focus, lambda block: tuple(entry for entry in block if not (entry.key == "prerequisite" and entry.value == first_parent)))
    rejects("missing AND parent", lambda: compare_documents(dropped, expected))
    cyclic = focus_mutation(and_focus, lambda block: replace_entry(block, ("relative_position_id",), and_focus))
    rejects("relative anchor cycle", lambda: check_layout(collect(cyclic)["focus"], added))
    offset = focus_mutation(and_focus, lambda block: block + parse("offset = { x = -84 y = 0 trigger = { always = yes } }"))
    rejects("double inherited political offset", lambda: compare_documents(offset, expected))
    spirit_path = next(relative for relative in current if relative.startswith("common/ideas/"))
    spirit = next(iter(named(one(one(current[spirit_path], "ideas"), "country"))))
    missing_modifier = replace_entry(current[spirit_path], ("ideas", "country", spirit, "modifier"), parse("stability_factor = 9"))
    rejects("spirit reward drift", lambda: compare_documents({**current, spirit_path: missing_modifier}, expected))
    path = "common/decisions/HOK_KOR_manchurian_followup.txt"
    category = next(iter(named(current[path])))
    project = "HOK_KOR_mc_material_recovery_project"
    body = named(one(current[path], category))[project]
    refund = replace_entry(current[path], (category, project, "cancel_effect"), one(body, "cancel_effect") + parse("add_political_power = 150"))
    rejects("cancellation PP refund", lambda: compare_documents({**current, path: refund}, expected))
    dropped_cleanup = replace_entry(current[path], (category, project, "cancel_effect"), ())
    rejects("M3 remaining regional temporary effects", lambda: check_regional_gates(collect({**current, path: dropped_cleanup})))
    wrong_flag = replace_entry(current[path], (category, project, "remove_effect"), parse("set_country_flag = wrong_cooldown"))
    rejects("shared cooldown typo", lambda: compare_documents({**current, path: wrong_flag}, expected))
    for identifier in ("HOK_KOR_yeo_rural_credit_project", "HOK_KOR_pak_current_output_project"):
        body = groups["decision"][identifier]
        mutations = (
            ("factory charge", ("modifier",), one(body, "modifier") + parse("civilian_factory_use = 2")),
            ("factory availability gate", ("available",), one(body, "available") + parse("num_of_civilian_factories_available_for_projects > 1")),
            ("AI factory gate", ("ai_will_do",), one(body, "ai_will_do") + parse("modifier = { factor = 0 NOT = { num_of_civilian_factories_available_for_projects > 5 } }")),
            ("stale political-power cost", ("cost",), "75"),
            ("lost PP AI guard", ("ai_will_do",), parse("factor = 0.5")),
        )
        for label, location, value in mutations:
            changed = {**groups, "decision": {**groups["decision"], identifier: replace_entry(body, location, value)}}
            rejects(f"communist {label}: {identifier}", lambda changed=changed: check_projects(changed))
    stale_state = focus_mutation(and_focus, lambda block: replace_entry(block, ("available",), parse("1031 = { is_owned_by = ROOT }")))
    rejects("obsolete Korean state ID", lambda: compare_documents(stale_state, expected))
    law = focus_mutation("KOR_independent_party_in_power", lambda block: replace_entry(block, ("completion_reward",), one(block, "completion_reward") + parse("add_ideas = partial_economic_mobilisation")))
    rejects("unguarded duplicate partial mobilization", lambda: compare_documents(law, expected))
    downgrade = focus_mutation(and_focus, lambda block: replace_entry(block, ("completion_reward",), one(block, "completion_reward") + parse("add_ideas = HOK_KOR_cmn_export_practice_1")))
    rejects("lower spirit added after upgrade", lambda: compare_documents(downgrade, expected))
    fragment = focus_mutation("HOK_KOR_hw_provincial_inventory", lambda block: replace_entry(block, ("available", "OR"),
                              parse("AND = { owns_state = 941 has_full_control_of_state = 941 }")))
    rejects("H stronghold accepts one split fragment", lambda: check_regional_gates(collect(fragment)))
    local = localisation_payloads()
    first = next(iter(local))
    missing_key = {**local, first: local[first].split(b"\n", 1)[0] + b"\n"}
    rejects("missing one language key", lambda: check_localisation(missing_key, groups, added))
    english = next(relative for relative in local if relative.startswith("localisation/english/"))
    rejects("English translation drift", lambda: check_localisation({**local, english: local[english] + b"# unexpected English mutation\n"}, groups, added))
    #20261107_kpopmodder: Mutate the verified previous prose layer in this historical self-test.
    prose = {relative: read_check_payload(ROOT / relative) for relative in PROSE_PATHS}
    english_prose = "localisation/english/HOK_KOR_industry_expansion_l_english.yml"
    rejects("English prose translation drift", lambda: check_prose_update({**prose, english_prose: prose[english_prose] + b"# unexpected English mutation\n"}))
    rejects("DDS exact-case mismatch", lambda: exact_case("gfx/interface/goals/HOK_KOR/Missing.dds", {Path(path).as_posix() for path in SECOND_WAVE_ASSET_PATHS}))
    rejects("missing local DDS", lambda: check_assets(groups, added, {}))
    #20261003_kpopmodder: Reject lifecycle and preservation regressions using bounded in-memory material-cycle mutations.
    emergency = groups["decision"][MATERIAL_DECISION]
    material_mutations = (
        ("active reuse", ("available",), parse(
            f"has_completed_focus = {MATERIAL_FOCUS} has_idea = {MATERIAL_TIERS[1]} has_civil_war = no has_capitulated = no")),
        ("double charge", ("complete_effect",), one(emergency, "complete_effect") + parse("add_political_power = -150")),
        ("stacked boost", ("complete_effect",), one(emergency, "complete_effect") + one(emergency, "complete_effect")),
        ("wrong cost", ("cost",), "75"),
        ("wrong duration", ("days_remove",), "45"),
        ("post-expiry cooldown", ("days_re_enable",), "90"),
        ("permanent-II cleanup", ("remove_effect",), parse(f"remove_ideas = {MATERIAL_TIERS[1]}")),
        ("persistent shared flag", ("cancel_effect",), one(emergency, "cancel_effect") + parse("set_country_flag = material_cycle_busy")),
    )
    for label, location, value in material_mutations:
        changed = {**groups, "decision": {**groups["decision"], MATERIAL_DECISION: replace_entry(emergency, location, value)}}
        rejects(f"material-cycle {label}", lambda changed=changed: check_material_cycle(changed))
    charged = {**groups, "decision": {**groups["decision"], MATERIAL_DECISION: emergency + parse("modifier = { civilian_factory_use = 2 }")}}
    rejects("material-cycle factory charge", lambda: check_material_cycle(charged))
    changed_ideas = {**groups, "idea": {**groups["idea"], MATERIAL_TIERS[1]: replace_entry(
        groups["idea"][MATERIAL_TIERS[1]], ("modifier",), parse("local_resources_factor = 0.9 production_lack_of_resource_penalty_factor = -0.9"))}}
    rejects("material-cycle permanent tier stacks emergency value", lambda: check_material_cycle(changed_ideas))
    locale = MATERIAL_LOCALES[0]
    frozen_material = {relative: read_material_cycle_source(relative) for relative in MATERIAL_LOCALES}
    missing_material_key = {**frozen_material, locale: re.sub(
        rb"(?m)^ " + MATERIAL_BOOST.encode() + rb"_desc:[^\r\n]*\r?\n?", b"", frozen_material[locale])}
    rejects("material-cycle temporary spirit description removed", lambda: check_material_cycle(groups, missing_material_key))
    print(f"PASS second-wave mutation self-test: {len(caught)} regressions rejected; immutable-source positive fixture accepted; no production writes")


#20261020_kpopmodder: Audit the bounded naval policy independently of the production text-hunk builder.
SHIPBUILDING_DECISIONS = "common/decisions/KOR_decision.txt"
SHIPBUILDING_IDEAS = "common/ideas/korea.txt"
SHIPBUILDING_NEW_IDEAS = "common/ideas/HOK_KOR_emergency_shipbuilding.txt"
SHIPBUILDING_GFX = "interface/HOK_KOR_emergency_shipbuilding_icons.gfx"
SHIPBUILDING_FOCUS = "KOR_vision_1950"
SHIPBUILDING_CATEGORY = "KOR_vision_1950_category"
SHIPBUILDING_DECISION = "HOK_KOR_enact_emergency_special_shipbuilding"
SHIPBUILDING_SPIRIT = "HOK_KOR_emergency_special_shipbuilding"
SHIPBUILDING_EXISTING = frozenset((FOCUS_PATH, SHIPBUILDING_DECISIONS, SHIPBUILDING_IDEAS))
SHIPBUILDING_LOCALES = tuple(
    f"localisation/{language}/HOK_KOR_emergency_shipbuilding_l_{language}.yml"
    for language in ("english", "korean"))
SHIPBUILDING_ARCHETYPES = (
    "ship_hull_light", "ship_hull_cruiser", "ship_hull_heavy", "ship_hull_carrier",
    "ship_hull_submarine", "support_ship_hull", "repair_ship_hull", "convoy",
)
SHIPBUILDING_SPRITES = {
    "GFX_HOK_KOR_decision_emergency_special_shipbuilding":
        "gfx/interface/decisions/HOK_KOR/emergency_shipbuilding/emergency_special_shipbuilding.dds",
    "GFX_idea_HOK_KOR_emergency_special_shipbuilding":
        "gfx/interface/ideas/HOK_KOR/emergency_special_shipbuilding.dds",
}


