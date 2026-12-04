#20261203_kpopmodder: Preserve check_korean_second_wave second wave projects in the legacy public namespace.
def check_projects(groups: dict[str, dict[str, Block]]) -> None:
    for identifier, block in groups["decision"].items():
        #20261003_kpopmodder: Keep the independent emergency program out of the older shared-cooldown contract.
        if identifier == MATERIAL_DECISION:
            continue
        require(scalar(block, "days_remove") == "90" and scalar(block, "fire_only_once") == "no", f"project lifetime changed: {identifier}")
        for key in ("available", "complete_effect", "cancel_trigger", "cancel_effect", "remove_effect"):
            require(bool(one(block, key)), f"project lacks {key}: {identifier}")
        for key in ("cancel_effect", "remove_effect"):
            require(not any(entry.key == "add_political_power" for entry in walk(one(block, key))), f"unreviewed project refund: {identifier}")
            cooldowns = [entry.value for entry in walk(one(block, key)) if entry.key == "set_country_flag" and isinstance(entry.value, tuple)]
            require(len(cooldowns) == 1 and scalar(cooldowns[0], "days") == "90", f"project cooldown changed: {identifier}/{key}")
    #20260923_kpopmodder: Preserve the two policy effects and PP-aware AI while removing every factory charge and gate.
    for identifier, modifier in (("HOK_KOR_yeo_rural_credit_project", "production_speed_buildings_factor"),
                                 ("HOK_KOR_pak_current_output_project", "industrial_capacity_factory")):
        block = groups["decision"][identifier]
        check_pp_only_project(identifier, block)
        require(one(block, "modifier") == parse(f"{modifier} = 0.10"), f"PP-only project effect changed: {identifier}")
        require(one(block, "ai_will_do") == parse("factor = 0.5 modifier = { factor = 0 NOT = { has_political_power > 149 } }"),
                f"PP-only project AI cost guard or weight changed: {identifier}")
    for identifier, block in groups["dynamic"].items():
        require(bool(one(block, "enable")) and bool(one(block, "remove_trigger")), f"state modifier lifetime missing: {identifier}")
        require(any(entry.key == "is_owned_by" and entry.value == "KOR" for entry in walk(one(block, "enable"))), f"state modifier owner gate missing: {identifier}")
        require(any(entry.key == "is_fully_controlled_by" and entry.value == "KOR" for entry in walk(one(block, "enable"))), f"state modifier control gate missing: {identifier}")


def check_regional_gates(groups: dict[str, dict[str, Block]]) -> None:
    # [2026-09-23]_kpopmodder: Model only the explicit ownership/control conjunctions; do not infer engine lifecycle.
    strongholds = ((716,), (745,), (328, 941), (717, 942, 943), (714, 944, 945), (761,), (715, 946), (610, 947))
    expected = tuple(Entry("AND", "=", tuple(item for state in region for item in (
        Entry("owns_state", "=", str(state)), Entry("has_full_control_of_state", "=", str(state))))) for region in strongholds)
    hwan = {identifier: block for identifier, block in groups["focus"].items() if identifier.startswith("HOK_KOR_hw_")}
    require(len(hwan) == 14, "expected fourteen Hwan stronghold consumers")
    for identifier, block in hwan.items():
        gate = one(one(block, "available"), "OR")
        require(gate == expected, f"Hwan must retain eight whole-region alternatives: {identifier}")
        alternatives = [entry.value for entry in gate]
        qualifies = lambda owned, controlled: any(
            {int(entry.value) for entry in region if entry.key == "owns_state"} <= owned
            and {int(entry.value) for entry in region if entry.key == "has_full_control_of_state"} <= controlled
            for region in alternatives)
        require(not qualifies(set(), set()), f"empty stronghold unexpectedly eligible: {identifier}")
        for region in strongholds:
            whole = set(region)
            require(qualifies(whole, whole), f"complete Hwan stronghold rejected: {identifier}/{region}")
            for state in region:
                require(not qualifies(whole - {state}, whole) and not qualifies(whole, whole - {state}),
                        f"partial Hwan ownership/control accepted: {identifier}/{region}/{state}")
    for policy, targets in (("local_services", {328, 941}), ("community_services", {328, 941}),
                            ("material_recovery", {328, 941, 714, 944, 945, 717, 942, 943}), ("municipal_routine", {328, 941})):
        identifier = f"HOK_KOR_mc_{policy}_project"
        block = groups["decision"][identifier]
        available_states = {int(entry.key) for entry in one(block, "available") if entry.key.isdigit()}
        require(available_states == targets, f"M project target conjunction changed: {identifier}")
        for state in targets:
            require(one(one(block, "available"), str(state)) == parse("is_owned_by = ROOT is_fully_controlled_by = ROOT"),
                    f"M project ownership/control weakened: {identifier}/{state}")
        for callback in ("cancel_effect", "remove_effect"):
            cleanup = one(block, callback)
            require({int(entry.key) for entry in cleanup if entry.key.isdigit()} == targets,
                    f"M project leaves temporary effects in other regions: {identifier}/{callback}")
            removed = {scalar(entry.value, "modifier") for entry in walk(cleanup)
                       if entry.key == "remove_dynamic_modifier" and isinstance(entry.value, tuple)}
            require(removed == {f"HOK_KOR_mc_{policy}_concentrated"}, f"M project removes permanent institution: {identifier}/{callback}")


