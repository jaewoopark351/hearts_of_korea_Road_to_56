#20261203_kpopmodder: Preserve check_korean_second_wave civic semantics in the legacy public namespace.
def civic_flat_decisions(document: Block) -> dict[str, Block]:
    result = {}
    for category in named(document).values():
        definitions = named(category)
        require(not result.keys() & definitions.keys(), "duplicate civic decision ID")
        result.update(definitions)
    return result


def check_civic_semantics(documents: dict[str, Block]) -> None:
    focuses = focus_blocks(documents[FOCUS_PATH])
    require(len(focuses) == 472 and CIVIC_FOCUS_IDS <= focuses.keys() and CIVIC_REMOVED not in focuses,
            "civic tree must contain 472 playable IDs, thirteen civic additions and no legacy cooperation node")
    tree = one(documents[FOCUS_PATH], "focus_tree")
    require(not children(tree, "shared_focus"), "legacy shared focus was imported into the playable tree")
    legacy = one(documents[CIVIC_LEGACY], "shared_focus")
    require(scalar(legacy, "id") == CIVIC_REMOVED and one(legacy, "available") == parse("always = no")
            and one(legacy, "ai_will_do") == parse("factor = 0") and one(legacy, "completion_reward") == (),
            "legacy focus lookup must remain registered, unavailable and reward-free")
    for identifier in CIVIC_FOCUS_IDS:
        focus = focuses[identifier]
        require(scalar(focus, "cost") == "5" and scalar(focus, "cancel_if_invalid") == "yes"
                and scalar(focus, "continue_if_invalid") == "no" and scalar(focus, "available_if_capitulated") == "no",
                f"civic 35-day cancellation contract changed: {identifier}")
        require(one(focus, "ai_will_do") and scalar(one(focus, "ai_will_do"), "factor") == "2",
                f"civic base AI weight changed: {identifier}")
        for entry in walk(focus):
            if entry.key in ("focus", "relative_position_id") and isinstance(entry.value, str):
                require(entry.value in focuses, f"unresolved civic focus link: {identifier}/{entry.value}")
    policy_focuses = {"HOK_KOR_civic_" + suffix for suffix in ("chaebol_cooperation", "nationalization", "break_monopolies")}
    for identifier in policy_focuses:
        excluded = {entry.value for entry in one(focuses[identifier], "mutually_exclusive") if entry.key == "focus"}
        require(excluded == policy_focuses - {identifier}, f"civic policy mutual exclusion changed: {identifier}")
    require(one(focuses["HOK_KOR_civic_industrial_compact"], "prerequisite")
            == parse("focus = KOR_liberal_party_sole_power focus = KOR_independent_party_in_power"),
            "civic democratic entry OR prerequisite changed")
    require(one(one(tree, "inlay_window"), "position") == parse("x = 1050 y = 1400")
            and scalar(one(tree, "inlay_window"), "id") == "HOK_KOR_civic_influence_inlay_window",
            "civic inlay placement/registration changed")
    effects = named(documents[CIVIC_EFFECTS])
    require(len(effects) == 18, "civic helper inventory changed")
    seed = one(effects["HOK_KOR_initialize_civic_system"], "if")
    require(one(seed, "limit") == parse("tag = KOR NOT = { has_country_flag = HOK_KOR_civic_system_initialized }"),
            "civic initialization lost its Korean once-only guard")
    require(children(seed, "set_variable") == [parse(f"{variable} = {value}")
            for variable, value in zip(CIVIC_VARIABLES, (60, 35, 20, 40))], "civic independent seed values changed")
    require(scalar(seed, "set_country_flag") == "HOK_KOR_civic_system_initialized"
            and scalar(seed, "HOK_KOR_sync_civic_state") == "yes", "civic initialization lifecycle changed")
    sync = effects["HOK_KOR_sync_civic_state"]
    require(children(sync, "clamp_variable") == [parse(f"var = {variable} min = 0 max = 100") for variable in CIVIC_VARIABLES],
            "civic four-variable 0..100 clamp changed")
    for faction in ("chaebol", "civic"):
        variable = f"HOK_KOR_{faction}_influence"
        branches = [entry.value for entry in sync if entry.key in ("if", "else_if") and isinstance(entry.value, tuple)
                    and any(item.key == "check_variable" and isinstance(item.value, tuple)
                            and scalar(item.value, "var") == variable for item in one(entry.value, "limit"))]
        require(len(branches) == 3, f"civic influence tier branch count changed: {faction}")
        for branch, threshold, tier in zip(branches, (75, 50, 25), ("dominant", "interfering", "established")):
            require(one(branch, "limit") == parse(f"check_variable = {{ var = {variable} value = {threshold} compare = greater_than_or_equals }}"),
                    f"civic tier threshold/order changed: {faction}/{tier}")
            ideas = {entry.value for entry in walk(branch) if entry.key == "add_ideas"}
            removed = {entry.value for entry in branch if entry.key == "remove_ideas"}
            require(ideas == {f"HOK_KOR_{faction}_{tier}"} and removed == {f"HOK_KOR_{faction}_{other}"
                    for other in ("dominant", "interfering", "established") if other != tier},
                    f"civic influence tier stacking changed: {faction}/{tier}")
    corruption_branches = [entry.value for entry in sync if entry.key in ("if", "else_if")
                           and isinstance(entry.value, tuple) and any(item.key == "check_variable"
                           and isinstance(item.value, tuple) and scalar(item.value, "var") == CIVIC_VARIABLES[2]
                           for item in one(entry.value, "limit"))]
    require([scalar(one(one(branch, "limit"), "check_variable"), "value") for branch in corruption_branches] == ["70", "40"],
            "civic corruption severe/moderate threshold order changed")
    for helper, selected in zip(("chaebol_cooperation", "civic_reform", "public_ownership"), CIVIC_POLICIES):
        choice = one(effects["HOK_KOR_select_" + helper], "if")
        require(one(choice, "limit") == parse("tag = KOR")
                and [entry.value for entry in choice if entry.key == "clr_country_flag"] == list(CIVIC_POLICIES)
                and selected in [entry.value for entry in choice if entry.key == "set_country_flag"],
                f"civic saved policy replacement changed: {helper}")
    actions = one(documents[CIVIC_ACTIONS], "on_actions")
    require([entry.key for entry in actions] == ["on_startup", "on_monthly_KOR"], "civic callback cadence changed")
    for callback, helper in (("on_startup", "HOK_KOR_register_legacy_civic_state"), ("on_monthly_KOR", "HOK_KOR_monthly_civic_update")):
        require(one(one(actions, callback), "effect") == parse(f"KOR = {{ {helper} = yes }}"),
                f"civic callback lost explicit Korean country scope: {callback}")
    registry = effects["HOK_KOR_register_legacy_civic_state"]
    require(registry[0] == Entry("HOK_KOR_initialize_civic_system", "=", "yes"), "legacy registration must initialize first")
    require({entry.value for entry in walk(registry) if entry.key == "has_completed_focus"}
            == {CIVIC_REMOVED, "HOK_KOR_civic_chaebol_cooperation", "KOR_taming_the_jaebeol", "KOR_confiscation_of_chaebol_assets"},
            "civic legacy/new completion lookup closure changed")
    for suffix in ("cooperation", "taming", "nationalization"):
        body = effects[f"HOK_KOR_legacy_{suffix}_adjustment"]
        guard = f"HOK_KOR_legacy_{suffix}_registered"
        require(one(one(body, "if"), "limit") == parse(f"tag = KOR NOT = {{ has_country_flag = {guard} }}")
                and scalar(one(body, "if"), "set_country_flag") == guard,
                f"civic legacy adjustment can repeat: {suffix}")
    require(effects["HOK_KOR_monthly_civic_update"][0] == Entry("HOK_KOR_register_legacy_civic_state", "=", "yes"),
            "monthly civic update lost legacy registration")
    decisions = civic_flat_decisions(documents[CIVIC_DECISIONS])
    require(len(decisions) == 13 and len(named(documents["common/decisions/categories/HOK_KOR_civic_categories.txt"])) == 2,
            "civic decision/category inventory must remain 13/2")
    for identifier, cost, duration in (
        ("secure_prosecutorial_records", "150", "45"), ("break_capture_networks", "200", "60"),
        ("restore_civilian_mandate", "200", "90"), ("independent_procurement_audit", "100", "60"),
        ("recover_air_procurement", "150", "60"), ("recover_rocket_procurement", "150", "60"),
    ):
        body = decisions["HOK_KOR_" + identifier]
        require(scalar(body, "cost") == cost and scalar(body, "days_remove") == duration,
                f"civic timed policy cost/duration changed: {identifier}")
    require(scalar(decisions["HOK_KOR_prosecutor_coup_countdown"], "days_mission_timeout") == "90",
            "civic coup warning mission must remain ninety days")
    for identifier in ("fast_track_air_contracts", "fast_track_rocket_contracts"):
        require(scalar(decisions["HOK_KOR_" + identifier], "cost") == "75", f"civic procurement cost changed: {identifier}")
    inlay = one(documents[CIVIC_INLAY], "HOK_KOR_civic_influence_inlay_window")
    require(scalar(inlay, "window_name") == "HOK_KOR_civic_influence_window"
            and one(inlay, "visible") == parse("tag = KOR has_country_flag = HOK_KOR_civic_system_initialized"),
            "civic inlay scope or initialization gate changed")
    buttons = named(one(inlay, "scripted_buttons"))
    require(set(buttons) == {identifier + "_button" for identifier in CIVIC_BUTTONS}, "civic four-button inventory changed")
    triggers = named(documents[CIVIC_TRIGGERS])
    require(triggers["HOK_KOR_civic_action_state_available"] == parse("tag = KOR has_country_flag = HOK_KOR_civic_system_initialized has_country_flag = HOK_KOR_civic_panel_unlocked has_capitulated = no has_civil_war = no NOT = { has_country_flag = HOK_KOR_civic_action_cooldown }"),
            "civic action state gate changed")
    require(triggers["HOK_KOR_civic_action_available"] == parse("HOK_KOR_civic_action_state_available = yes NOT = { has_political_power < 50 }"),
            "civic GUI readiness must retain the separate PP gate")
    for identifier in CIVIC_BUTTONS:
        wrapper = effects[identifier]
        require([entry.value for entry in walk(wrapper) if entry.key == "add_political_power"] == ["-50"],
                f"civic GUI action must charge PP50 once: {identifier}")
        require(scalar(decisions[identifier], "cost") == "50"
                and not any(entry.key == "add_political_power" for entry in walk(decisions[identifier])),
                f"civic decision duplicated or removed its engine charge: {identifier}")
        require(one(buttons[identifier + "_button"], "click_effect") == parse(identifier + " = yes"),
                f"civic inlay click helper changed: {identifier}")
        helper = effects[identifier.replace("HOK_KOR_", "HOK_KOR_apply_", 1)]
        require(children(one(helper, "if"), "set_country_flag") == [parse("flag = HOK_KOR_civic_action_cooldown value = 1 days = 90")]
                and scalar(one(helper, "if"), "HOK_KOR_sync_civic_state") == "yes",
                f"civic action lost shared cooldown/sync: {identifier}")
    ideas = named(one(one(documents[CIVIC_IDEAS], "ideas"), "country"))
    require(len(ideas) == 20 and all(one(idea, "allowed_civil_war") == parse("always = no") for idea in ideas.values()),
            "civic twenty country spirits/civil-war exclusion changed")
    events_list = children(documents[CIVIC_EVENTS], "country_event")
    events = {scalar(event, "id"): event for event in events_list}
    require(len(events) == len(events_list) == 11
            and set(events) == {f"HOK_KOR_CIVIC.{number}" for number in (1, 2, 3, 11, 12, 13, 20, 21, 22, 23, 24)},
            "civic event namespace/inventory changed")
    for identifier, event in events.items():
        require(scalar(event, "is_triggered_only") == "yes" and Entry("tag", "=", "KOR") in one(event, "trigger"),
                f"civic event lost triggered-only Korean scope: {identifier}")
    scope_forbidden = {"every_country", "any_country", "random_country", "every_state", "any_state", "random_state",
                       "every_owned_state", "every_controlled_state", "capital_scope", "owner", "controller"}
    for relative in (CIVIC_EFFECTS, CIVIC_TRIGGERS, CIVIC_EVENTS, CIVIC_ACTIONS, CIVIC_DECISIONS, CIVIC_INLAY):
        require(not any(entry.key in scope_forbidden for entry in walk(documents[relative])),
                f"civic country logic gained a broad/foreign/state scope: {relative}")
    orders = named(one(documents["common/decisions/KOR_decision.txt"], "KOR_jaebeol_category"))
    for identifier in ("KOR_order_to_samsung", "KOR_order_to_hyundai", "KOR_order_to_sk"):
        expected = parse("OR = { has_completed_focus = HOK_KOR_civic_chaebol_cooperation has_country_flag = HOK_KOR_legacy_cooperation_registered has_completed_focus = KOR_cooperation_with_the_jaebeol has_completed_focus = KOR_taming_the_jaebeol }")
        require(one(orders[identifier], "available") == expected and one(orders[identifier], "visible") == expected,
                f"civic company-order access regression: {identifier}")


