#20261203_kpopmodder: Preserve check_korean_focus_update ideas in the legacy public namespace.
def check_ideas(ideas: dict[str, Block]) -> None:
    expected = {
        "energy_coordination_1": ("factory_energy_consumption", "-0.10"),
        "energy_coordination_2": ("factory_energy_consumption", "-0.20"),
        "energy_coordination_3": ("factory_energy_consumption", "-0.30"),
        "workforce_1": ("production_factory_efficiency_gain_factor", "0.30"),
        "workforce_2": ("production_factory_efficiency_gain_factor", "0.60"),
        "night_school_spirit": ("research_speed_factor", "0.10"),
        "mass_production_1": ("production_factory_max_efficiency_factor", "0.15"),
        "mass_production_2": ("production_factory_max_efficiency_factor", "0.30"),
        "flexible_production_1": ("line_change_production_efficiency_factor", "0.20"),
        "flexible_production_2": ("line_change_production_efficiency_factor", "0.40"),
        "quality_control": ("production_factory_start_efficiency_factor", "0.10"),
        "procurement_spirit_2": ("production_factory_max_efficiency_factor", "0.10"),
        "accountable_administration_idea": ("political_power_gain", "1.0"),
        "public_accounts_idea": ("political_power_gain", "1.0"),
        "rural_education_idea": ("research_speed_factor", "0.10"),
        "volunteer_supply_idea": ("supply_consumption_factor", "-0.10"),
        "formation_spirit_1": ("air_mission_efficiency", "0.10"),
        "formation_spirit_2": ("air_mission_efficiency", "0.30"),
    }
    require(len(ideas) == 29, "expected 29 expansion ideas")
    for suffix, (modifier, value) in expected.items():
        require(scalar(one(ideas[PREFIX + suffix], "modifier"), modifier) == value, f"latest idea reward changed: {suffix}/{modifier}")
    #20260923_kpopmodder: Carry the final flat PP reward into the upgrade while retaining its stability and government gates.
    require(one(ideas[PREFIX + "accountable_administration_idea"], "modifier") == parse("political_power_gain = 1.0"), "civil-service flat reward changed")
    require(one(ideas[PREFIX + "public_accounts_idea"], "modifier") == parse("political_power_gain = 1.0 stability_factor = 0.02"), "public-accounts upgraded rewards changed")
    for suffix in ("accountable_administration_idea", "public_accounts_idea"):
        require(one(ideas[PREFIX + suffix], "cancel") == parse("NOT = { has_government = democratic }"), f"democratic administration cancellation changed: {suffix}")
    for stage in (1, 2):
        require(scalar(one(ideas[f"HOK_KOR_mass_production_{stage}"], "modifier"), "line_change_production_efficiency_factor") == "-0.05", "mass-production tradeoff removed")
        require(scalar(one(ideas[f"HOK_KOR_flexible_production_{stage}"], "modifier"), "production_factory_max_efficiency_factor") == "-0.025", "flexible-production tradeoff removed")
    for suffix in ("procurement_spirit_1", "procurement_spirit_2"):
        require(not any(entry.key in ("equipment_bonus", "production_factory_efficiency_gain_factor", "industrial_capacity_factory") for entry in walk(ideas[PREFIX + suffix])), "unapproved infantry-production bonus was introduced")
    treaty = ideas["HOK_KOR_license_participant_idea"]
    for callback, effect in (("on_add", "add_relation_modifier"), ("on_remove", "remove_relation_modifier")):
        body = one(treaty, callback)
        require(one(body, effect) == parse("target = KOR modifier = HOK_KOR_asian_license_relation"), f"treaty direct callback changed: {callback}")
        require(one(one(body, "KOR"), effect) == parse("target = PREV modifier = HOK_KOR_asian_license_relation"), f"treaty reciprocal callback changed: {callback}")


