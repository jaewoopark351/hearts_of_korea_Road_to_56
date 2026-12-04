#20261203_kpopmodder: Preserve check_korean_focus_update allied projects in the legacy public namespace.
def check_allied_projects(decisions: dict[str, Block]) -> None:
    block = decisions["HOK_KOR_finance_allied_industry"]
    for key, expected in (("cost", "150"), ("days_remove", "180"), ("fire_only_once", "no")):
        require(scalar(block, key) == expected, f"allied investment contract changed: {key}")
    check_pp_only_project("HOK_KOR_finance_allied_industry", block)
    require(not one(block, "cancel_effect"), "allied cancellation grants a reward")
    for key in ("available", "visible", "target_trigger", "cancel_trigger"):
        require(not any(entry.key in ("has_country_flag", "check_variable") for entry in walk(one(block, key))), f"allied historical flags/counter lock repeats in {key}")
    available = one(one(block, "available"), "FROM")
    eligible = one(available, "any_owned_state")
    require(eligible == parse("is_core_of = PREV is_fully_controlled_by = PREV free_building_slots = { building = industrial_complex size > 0 include_locked = yes }"), "allied investment recipient eligibility changed")
    cancel_from = one(one(one(block, "cancel_trigger"), "OR"), "FROM")
    negative_space = [child for child in children(one(cancel_from, "OR"), "NOT") if children(child, "any_owned_state")]
    require(len(negative_space) == 1 and one(negative_space[0], "any_owned_state") == eligible, "allied project must cancel when no eligible recipient state remains")
    finish = one(one(block, "remove_effect"), "if")
    chosen = one(one(finish, "FROM"), "random_owned_state")
    require(one(chosen, "limit") == eligible, "allied reward must recheck recipient core/control/space")
    require(scalar(chosen, "add_extra_state_shared_building_slots") == "1", "allied investment slot reward changed")
    require(one(chosen, "add_building_construction") == parse("type = industrial_complex level = 1 instant_build = yes"), "allied investment construction reward changed")
    require(sum(entry.key == "add_building_construction" for entry in walk(block)) == 1, "allied project grants construction more than once")
    for identifier, equipment, amount in (("HOK_KOR_send_medical_equipment", "support_equipment", 50), ("HOK_KOR_send_relief_equipment", "infantry_equipment", 100)):
        aid = decisions[identifier]
        finish = one(one(aid, "complete_effect"), "if")
        expected_stockpile = parse(f"{equipment} > {amount - 1}")
        require(one(one(aid, "available"), "has_equipment") == expected_stockpile and one(one(finish, "limit"), "has_equipment") == expected_stockpile, f"aid stockpile check missing: {identifier}")
        require(one(finish, "send_equipment") == parse(f"type = {equipment} amount = {amount} target = FROM"), f"aid transfer changed: {identifier}")
        require(not any(entry.key == "add_equipment_to_stockpile" for entry in walk(aid)), f"aid creates free equipment: {identifier}")


