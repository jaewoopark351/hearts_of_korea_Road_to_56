#20261203_kpopmodder: Preserve check_korean_focus_update regional projects in the legacy public namespace.
def state_context(building: str, slots: int = 2) -> dict:
    return {"is_owned_by": "ROOT", "is_fully_controlled_by": "ROOT", "is_coastal": "yes", "slots": {building: slots}}


#20260923_kpopmodder: Require the reviewed political-power-only cost without retaining human or AI factory gates.
def check_pp_only_project(identifier: str, block: Block) -> None:
    require(scalar(block, "cost") == "150", f"PP-only project cost changed: {identifier}")
    require(not any(entry.key in ("civilian_factory_use", "num_of_civilian_factories_available_for_projects")
                    for entry in walk(block)), f"PP-only project retains a factory charge or gate: {identifier}")


def check_regional_projects(decisions: dict[str, Block]) -> None:
    contracts = {
        "HOK_KOR_pyeongan_industry_project": (527, "arms_factory"),
        "HOK_KOR_gangwon_industry_project": (1144, "industrial_complex"),
        "HOK_KOR_chungcheong_industry_project": (1145, "industrial_complex"),
        "HOK_KOR_gyeongsang_shipbuilding_project": (920, "dockyard"),
    }
    for identifier, (state_id, building) in contracts.items():
        block = decisions[identifier]
        for key, expected in (("cost", "150"), ("days_remove", "90"), ("fire_only_once", "no")):
            require(scalar(block, key) == expected, f"regional contract changed: {identifier}/{key}")
        check_pp_only_project(identifier, block)
        require(not one(block, "cancel_effect"), f"cancellation grants a reward: {identifier}")
        require(scalar(one(one(block, "highlight_states"), "highlight_state_targets"), "state") == str(state_id), f"incorrect highlighted state: {identifier}")
        available, cancel = one(block, "available"), one(block, "cancel_trigger")
        finish = one(one(block, "remove_effect"), "if")
        completion = one(finish, "limit")
        reward = one(finish, str(state_id))
        require(scalar(reward, "add_extra_state_shared_building_slots") == "1", f"regional slot reward: {identifier}")
        require(one(reward, "add_building_construction") == parse(f"type = {building} level = 1 instant_build = yes"), f"regional construction reward: {identifier}")
        require(sum(entry.key == "add_building_construction" for entry in walk(block)) == 1, f"duplicate regional construction effect: {identifier}")
        require(not any(entry.key in ("has_country_flag", "check_variable") for section in (available, one(block, "visible")) for entry in walk(section)), f"historical completion marker still locks repeatability: {identifier}")
        context = {"has_capitulated": "no", "civilian_factories": 5, "states": {state_id: state_context(building)}}
        require(evaluate(available, context) and evaluate(completion, context) and not evaluate(cancel, context), f"positive regional contract rejected: {identifier}")
        for property_name, value in (("is_owned_by", "OTHER"), ("is_fully_controlled_by", "OTHER"), ("slots", {building: 0})):
            negative = copy.deepcopy(context)
            negative["states"][state_id][property_name] = value
            require(not evaluate(available, negative) and not evaluate(completion, negative) and evaluate(cancel, negative), f"regional loss/space guard missing: {identifier}/{property_name}")
        require(evaluate(available, {**context, "civilian_factories": 0}), f"regional project still needs free civilian factories: {identifier}")
        defeated = {**context, "has_capitulated": "yes"}
        require(not evaluate(available, defeated) and not evaluate(completion, defeated) and evaluate(cancel, defeated), f"regional capitulation guard missing: {identifier}")


