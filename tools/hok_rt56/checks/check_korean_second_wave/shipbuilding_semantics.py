#20261203_kpopmodder: Preserve check_korean_second_wave shipbuilding semantics in the legacy public namespace.
def check_shipbuilding_semantics(documents: dict[str, Block], ancestors: dict[str, Block]) -> None:
    focuses = focus_blocks(documents[FOCUS_PATH])
    old_focuses = focus_blocks(ancestors[FOCUS_PATH])
    require(len(focuses) == len(old_focuses) == 472 and focuses.keys() == old_focuses.keys(),
            "shipbuilding changed the playable focus inventory")
    old_focus = old_focuses[SHIPBUILDING_FOCUS]
    reward = one(old_focus, "completion_reward")
    require(reward == parse("add_ideas = KOR_vision_1950 navy_experience = 50"),
            "shipbuilding inherited focus reward changed")
    require(scalar(focuses[SHIPBUILDING_FOCUS], "cost") == "5", "shipbuilding changed the 35-day focus")
    expected_focus = replace_entry(ancestors[FOCUS_PATH], ("focus_tree",), tuple(
        Entry(entry.key, entry.op, replace_entry(entry.value, ("completion_reward",),
              reward + parse(f"unlock_decision_tooltip = {SHIPBUILDING_DECISION}")))
        if entry.key == "focus" and scalar(entry.value, "id") == SHIPBUILDING_FOCUS else entry
        for entry in one(ancestors[FOCUS_PATH], "focus_tree")))
    require(documents[FOCUS_PATH] == expected_focus,
            "shipbuilding changed focus prerequisites, timing, AI, layout, existing rewards or unrelated content")
    old_idea = one(one(one(ancestors[SHIPBUILDING_IDEAS], "ideas"), "country"), SHIPBUILDING_FOCUS)
    require(one(old_idea, "modifier") == parse("industrial_capacity_dockyard = 0.2"),
            "shipbuilding permanent dockyard ancestor changed")
    expected_ideas = replace_entry(ancestors[SHIPBUILDING_IDEAS],
                                  ("ideas", "country", SHIPBUILDING_FOCUS, "modifier", "industrial_capacity_dockyard"), "0.3")
    require(documents[SHIPBUILDING_IDEAS] == expected_ideas,
            "shipbuilding permanent reward must be +30 percent with all other ideas preserved")
    decision = parse(f"""
        icon = GFX_HOK_KOR_decision_emergency_special_shipbuilding
        allowed = {{ tag = KOR }}
        visible = {{ has_completed_focus = {SHIPBUILDING_FOCUS} }}
        available = {{ has_completed_focus = {SHIPBUILDING_FOCUS} NOT = {{ has_idea = {SHIPBUILDING_SPIRIT} }} }}
        cost = 150 fire_only_once = no days_re_enable = 0
        complete_effect = {{ add_timed_idea = {{ idea = {SHIPBUILDING_SPIRIT} days = 180 }} }}
        ai_will_do = {{ factor = 1 }}
    """)
    category = one(documents[SHIPBUILDING_DECISIONS], SHIPBUILDING_CATEGORY)
    require(one(category, SHIPBUILDING_DECISION) == decision,
            "shipbuilding decision cost, focus gate, no-stack, repeat, duration, cooldown or AI contract changed")
    old_category = one(ancestors[SHIPBUILDING_DECISIONS], SHIPBUILDING_CATEGORY)
    require(set(named(old_category)) == {f"KOR_vision_1950_step_{number}" for number in (1, 2, 3)},
            "shipbuilding inherited three fleet milestones changed")
    expected_decisions = replace_entry(ancestors[SHIPBUILDING_DECISIONS], (SHIPBUILDING_CATEGORY,),
                                      (Entry(SHIPBUILDING_DECISION, "=", decision), *old_category))
    require(documents[SHIPBUILDING_DECISIONS] == expected_decisions,
            "shipbuilding changed a legacy milestone, category, migrated state reference or unrelated decision")
    bonuses = tuple(Entry(archetype, "=", parse("build_cost_ic = -0.5 instant = yes"))
                    for archetype in SHIPBUILDING_ARCHETYPES)
    spirit = parse(f"""
        picture = {SHIPBUILDING_SPIRIT}
        allowed = {{ original_tag = KOR }}
        allowed_civil_war = {{ always = yes }} removal_cost = -1
    """) + (Entry("equipment_bonus", "=", bonuses),)
    expected_spirit = (Entry("ideas", "=", (Entry("country", "=", (Entry(SHIPBUILDING_SPIRIT, "=", spirit),)),)),)
    require(documents[SHIPBUILDING_NEW_IDEAS] == expected_spirit,
            "shipbuilding must contain one temporary spirit with exactly eight immediate -50 percent cost bonuses")


