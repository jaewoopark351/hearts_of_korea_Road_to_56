#20261203_kpopmodder: Preserve check_korean_second_wave material cycle in the legacy public namespace.
def check_material_cycle(groups: dict[str, dict[str, Block]], payloads: dict[str, bytes] | None = None) -> None:
    lock = material_cycle_lock()
    require(set(lock["runtime_text"]) == {MATERIAL_IDEA_PATH, MATERIAL_DECISION_PATH, MATERIAL_CATEGORY_PATH,
                                          MATERIAL_GFX_PATH, *MATERIAL_LOCALES},
            "material-cycle runtime allowlist must remain six text files without map or on_action changes")
    require(set(lock["runtime_assets"]) == set(MATERIAL_SPRITES.values()), "material-cycle artwork allowlist changed")
    require(FOCUS_PATH in lock["preserved_runtime"], "material-cycle update must pin the pre-tooltip focus tree")
    for relative, digest in lock["preserved_runtime"].items():
        #20261010_kpopmodder: Reverse both strict overlays before checking the original material-cycle preservation pins.
        #20261107_kpopmodder: Keep immutable material-cycle preservation pins under the split layer.
        data = historical_civic_payload(relative, read_check_payload(ROOT / relative))
        #20261010_kpopmodder: Recover both the focus and royal-idea ancestors before testing unchanged historical pins.
        if relative in (FOCUS_PATH, ROYAL_IDEA_PATH):
            data = remove_royal_update(relative, data)
        if relative == FOCUS_PATH:
            data = remove_focus_tooltip_update(remove_focus_prerequisite_update(data))
        #20261011_kpopmodder: Preserve immutable historical map pins beneath the narrowly audited missile placement repair.
        if relative == "map/buildings.txt":
            data = historical_map_buildings(data)
        require(hashlib.sha256(data).hexdigest().upper() == digest.upper(),
                f"material-cycle update changed preserved runtime: {relative}")

    original = named(one(one(parse(read_second_wave_source(MATERIAL_IDEA_PATH).decode("utf-8-sig")), "ideas"), "country"))
    ideas = groups["idea"]
    selected_ideas = named(one(one(read(ROOT / MATERIAL_IDEA_PATH), "ideas"), "country"))
    require(selected_ideas.keys() == original.keys() | {MATERIAL_BOOST}, "material-cycle update changed inherited idea IDs")
    for identifier, baseline in original.items():
        if identifier in MATERIAL_TIERS:
            amount = "0.3" if identifier == MATERIAL_TIERS[0] else "0.6"
            baseline = replace_entry(baseline, ("modifier",), parse(
                f"local_resources_factor = {amount} production_lack_of_resource_penalty_factor = -{amount}"))
        require(ideas[identifier] == baseline, f"material-cycle update changed an unrelated idea or tier field: {identifier}")
    boost = ideas[MATERIAL_BOOST]
    require(one(boost, "allowed") == parse("original_tag = KOR")
            and one(boost, "allowed_civil_war") == parse("always = no")
            and scalar(boost, "removal_cost") == "-1", "temporary material-cycle idea ownership/civil-war contract changed")
    require(one(boost, "modifier") == parse("local_resources_factor = 0.3 production_lack_of_resource_penalty_factor = -0.3"),
            "temporary material-cycle reward must remain +30%/-30%")
    require(one(boost, "cancel") == parse(
        f"OR = {{ has_civil_war = yes has_capitulated = yes NOT = {{ has_idea = {MATERIAL_TIERS[1]} }} }}"),
        "temporary material-cycle idea must expire on civil war, capitulation or base-II loss")

    focuses = groups["focus"]
    require(one(focuses["HOK_KOR_cmn_scrap_collection"], "completion_reward") == parse(f"add_ideas = {MATERIAL_TIERS[0]}"),
            "scrap collection no longer grants only material-cycle I")
    require(one(focuses[MATERIAL_FOCUS], "completion_reward") == parse(
        f"if = {{ limit = {{ has_idea = {MATERIAL_TIERS[0]} }} swap_ideas = {{ remove_idea = {MATERIAL_TIERS[0]} add_idea = {MATERIAL_TIERS[1]} }} }} "
        f"else = {{ add_ideas = {MATERIAL_TIERS[1]} }} unlock_decision_tooltip = {MATERIAL_DECISION}"),
        "material-cycle II must replace I without stacking the lower tier and retain the decision notice")
    require(one(focuses[MATERIAL_FOCUS], "prerequisite") == parse("focus = HOK_KOR_cmn_foundry_exchange"),
            "closed material-cycle prerequisite changed")
    for identifier, reward in (
        ("HOK_KOR_cmn_ore_classification", "add_tech_bonus = { name = HOK_KOR_cmn_ore_classification bonus = 1.5 uses = 1 category = industry }"),
        ("HOK_KOR_cmn_coke_testing", "add_tech_bonus = { name = HOK_KOR_cmn_coke_testing bonus = 1.0 uses = 1 category = excavation_tech }"),
        ("HOK_KOR_cmn_foundry_exchange", "add_political_power = 150"),
    ):
        require(one(focuses[identifier], "completion_reward") == parse(reward), f"material-cycle update lost an existing secondary reward: {identifier}")

    decision = groups["decision"][MATERIAL_DECISION]
    category = groups["category"][MATERIAL_CATEGORY]
    require(one(decision, "allowed") == one(category, "allowed") == parse("original_tag = KOR"),
            "material-cycle decision/category must remain KOR-owned")
    require(one(decision, "visible") == one(category, "visible") == parse(f"has_completed_focus = {MATERIAL_FOCUS}"),
            "material-cycle decision/category must unlock from the existing II focus")
    require(one(decision, "available") == parse(
        f"has_completed_focus = {MATERIAL_FOCUS} has_idea = {MATERIAL_TIERS[1]} has_civil_war = no has_capitulated = no "
        f"NOT = {{ has_idea = {MATERIAL_BOOST} }}"), "material-cycle availability must forbid active reuse and invalid country states")
    check_pp_only_project(MATERIAL_DECISION, decision)
    for field, value in (("cost", "150"), ("days_remove", "90"), ("days_re_enable", "0"), ("fire_only_once", "no")):
        require(scalar(decision, field) == value, f"material-cycle cost/duration/repeat contract changed: {field}")
    require(one(decision, "complete_effect") == parse(f"add_timed_idea = {{ idea = {MATERIAL_BOOST} days = 90 }}"),
            "material-cycle program must grant exactly one 90-day temporary idea without a second charge")
    require(one(decision, "cancel_trigger") == parse(
        f"OR = {{ NOT = {{ has_idea = {MATERIAL_TIERS[1]} }} has_civil_war = yes has_capitulated = yes }}"),
        "material-cycle project cancellation conditions changed")
    cleanup = parse(f"if = {{ limit = {{ has_idea = {MATERIAL_BOOST} }} remove_ideas = {MATERIAL_BOOST} }}")
    require(one(decision, "cancel_effect") == one(decision, "remove_effect") == cleanup,
            "material-cycle cleanup must remove only the temporary idea without a refund, permanent removal or cooldown")
    require(one(decision, "ai_will_do") == parse("factor = 0.5 modifier = { factor = 0 NOT = { has_political_power > 149 } }"),
            "material-cycle AI weight or PP guard changed")
    allowed_keys = {
        "allowed", "original_tag", "allowed_civil_war", "always", "removal_cost", "picture", "modifier",
        "local_resources_factor", "production_lack_of_resource_penalty_factor", "cancel", "OR", "NOT",
        "has_civil_war", "has_capitulated", "has_idea", "icon", "visible", "has_completed_focus", "available",
        "cost", "days_remove", "days_re_enable", "fire_only_once", "complete_effect", "add_timed_idea", "idea", "days",
        "cancel_trigger", "cancel_effect", "remove_effect", "if", "limit", "remove_ideas", "ai_will_do", "factor", "has_political_power",
    }
    require(all(entry.key in allowed_keys for block in (boost, decision, category) for entry in walk(block)),
            "material-cycle program introduced a scope switch, map target, persistent flag/variable or unreviewed command")
    for identifier, texture in MATERIAL_SPRITES.items():
        require(groups["sprite"][identifier] == parse(f'name = "{identifier}" texturefile = "{texture}"'),
                f"material-cycle sprite mapping changed: {identifier}")
    require(scalar(boost, "picture") == "HOK_KOR_icon_cmn_emergency_material_cycle_boost"
            and scalar(decision, "icon") == "GFX_HOK_KOR_decision_cmn_emergency_material_cycle"
            and scalar(category, "icon") == "GFX_HOK_KOR_decision_category_cmn_material_cycle_projects",
            "material-cycle artwork consumer changed")

    #20261003_kpopmodder: This historical contract uses the frozen material prose; the newest actual output is checked separately.
    payloads = {relative: read_material_cycle_source(relative) for relative in MATERIAL_LOCALES} if payloads is None else payloads
    new_keys = {identifier + suffix for identifier in (MATERIAL_BOOST, MATERIAL_DECISION, MATERIAL_CATEGORY) for suffix in ("", "_desc")}
    changed_descriptions = {identifier + "_desc" for identifier in MATERIAL_TIERS}
    pattern = re.compile(r'(?m)^\s+([A-Za-z0-9_.-]+):\d+ "((?:[^"\\\r\n]|\\.)*)"\s*$')
    for relative in MATERIAL_LOCALES:
        baseline = read_localisation_source(relative)
        data = payloads[relative]
        old_entries = pattern.findall(baseline.decode("utf-8-sig"))
        new_entries = pattern.findall(data.decode("utf-8-sig"))
        old_order, new_order = [key for key, _ in old_entries], [key for key, _ in new_entries]
        require(new_order[:len(old_order)] == old_order and set(new_order[len(old_order):]) == new_keys
                and len(new_order) == len(old_order) + 6, f"material-cycle localisation changed old key order or its six-key addition: {relative}")
        values = dict(new_entries)
        require(all(values[key] == value for key, value in old_entries if key not in changed_descriptions),
                f"material-cycle localisation changed unrelated prose: {relative}")
        require(all(values[key].strip() for key in new_keys | changed_descriptions), f"empty material-cycle description: {relative}")
        old_notes = [line for line in baseline.decode("utf-8-sig").splitlines() if line.lstrip().startswith("#")]
        require(all(note in data.decode("utf-8-sig").splitlines() for note in old_notes), f"material-cycle localisation lost contributor notes: {relative}")


