#20261203_kpopmodder: Preserve check_korean_focus_update school project in the legacy public namespace.
def check_school(focus: Block) -> None:
    available = one(focus, "available")
    finish = one(one(focus, "completion_reward"), "if")
    guard = one(finish, "limit")
    states = {525, 919, 1145}
    require({int(entry.key) for entry in finish if entry.key.isdigit()} == states, "civic-school factory recipients changed")
    for state_id in states:
        reward = one(finish, str(state_id))
        require(scalar(reward, "add_extra_state_shared_building_slots") == "2", "civic-school slot reward changed")
        require(one(reward, "add_building_construction") == parse("type = industrial_complex level = 2 instant_build = yes"), "civic-school factory reward changed")
    context = {"has_government": "democratic", "states": {state_id: state_context("industrial_complex") for state_id in states}}
    require(evaluate(available, context) and evaluate(guard, context), "positive civic-school condition rejected")
    for state_id in states:
        for key, value in (("is_owned_by", "OTHER"), ("is_fully_controlled_by", "OTHER"), ("slots", {"industrial_complex": 1})):
            negative = copy.deepcopy(context)
            negative["states"][state_id][key] = value
            require(not evaluate(available, negative) and not evaluate(guard, negative), f"civic-school all-recipient guard missing: {state_id}/{key}")


