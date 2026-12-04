#20261203_kpopmodder: Preserve check_korean_second_wave reference closure in the legacy public namespace.
def check_references(groups: dict[str, dict[str, Block]], added: set[str]) -> None:
    focuses = groups["focus"]
    all_ideas = set()
    for path in (ROOT / "common/ideas").glob("*.txt"):
        for container in children(read(path), "ideas"):
            for group in container:
                if isinstance(group.value, tuple):
                    all_ideas.update(named(group.value))
    blocks = [focuses[identifier] for identifier in added] + [block for kind in ("idea", "decision", "category", "dynamic") for block in groups[kind].values()]
    for entry in (item for block in blocks for item in walk(block)):
        if isinstance(entry.value, str):
            targets = {"focus": focuses, "has_completed_focus": focuses, "relative_position_id": focuses,
                       "unlock_decision_tooltip": groups["decision"], "add_ideas": all_ideas,
                       "remove_ideas": all_ideas, "add_idea": all_ideas, "remove_idea": all_ideas,
                       "has_idea": all_ideas, "idea": all_ideas}
            if entry.key in targets and entry.value.startswith(PREFIX):
                require(entry.value in targets[entry.key], f"unresolved second-wave {entry.key}: {entry.value}")
        if entry.key in ("add_dynamic_modifier", "remove_dynamic_modifier", "has_dynamic_modifier") and isinstance(entry.value, tuple):
            identifier = scalar(entry.value, "modifier")
            if identifier.startswith(PREFIX):
                require(identifier in groups["dynamic"], f"unresolved state modifier: {identifier}")
    tooltip_keys = {entry.value for block in blocks for entry in walk(block)
                    if entry.key in ("custom_effect_tooltip", "custom_modifier_tooltip", "tooltip")
                    and isinstance(entry.value, str) and entry.value.startswith(PREFIX)}
    for language in ("english", "korean"):
        require(tooltip_keys <= localisation_keys(ROOT, language), f"missing {language} second-wave tooltip keys")
    # [2026-09-23]_kpopmodder: Resolve research rewards against the actual host/schema databases, separately from source equivalence.
    tech_ids, tech_categories = set(), set()
    for path in effective_files("common/technologies"):
        for container in children(read(path), "technologies"):
            for entry in container:
                if isinstance(entry.value, tuple):
                    tech_ids.add(entry.key)
                    for categories in children(entry.value, "categories"):
                        tech_categories.update(item.key for item in categories)
    wanted_mios = {entry.key[4:] for block in blocks for entry in walk(block) if entry.key.startswith("mio:")}
    mio_ids = set()
    for path in effective_files("common/military_industrial_organization/organizations"):
        text = path.read_bytes().decode("utf-8-sig")
        if any(identifier in mask_comments(text) for identifier in wanted_mios):
            mio_ids.update(named(parse(text)))
    for entry in (item for block in blocks for item in walk(block)):
        if entry.key == "technology":
            require(entry.value in tech_ids, f"missing host technology: {entry.value}")
        elif entry.key == "category" and isinstance(entry.value, str):
            require(entry.value in tech_categories, f"missing host research category: {entry.value}")
        elif entry.key == "set_technology" and isinstance(entry.value, tuple):
            require(all(item.key == "popup" or item.key in tech_ids for item in entry.value), "missing granted host technology")
        elif entry.key.startswith("mio:"):
            require(entry.key[4:] in mio_ids, f"missing host MIO: {entry.key}")
    collisions = {kind: (set(groups[kind]) if kind != "focus" else added, directory) for kind, directory in (
        ("focus", "common/national_focus"), ("idea", "common/ideas"), ("decision", "common/decisions"),
        ("category", "common/decisions/categories"), ("dynamic", "common/dynamic_modifiers"))}
    check_new_id_collisions(collisions, {Path(path).as_posix() for path in runtime_paths()})



#20261012_kpopmodder: Validate the complete civic source layer separately, recovering strict ancestors for all historical contracts.
CIVIC_DECISIONS = "common/decisions/HOK_KOR_civic_decisions.txt"
CIVIC_IDEAS = "common/ideas/HOK_KOR_civic_ideas.txt"
CIVIC_EFFECTS = "common/scripted_effects/HOK_KOR_civic_effects.txt"
CIVIC_TRIGGERS = "common/scripted_triggers/HOK_KOR_civic_triggers.txt"
CIVIC_ACTIONS = "common/on_actions/HOK_KOR_civic_on_actions.txt"
CIVIC_EVENTS = "events/HOK_KOR_civic_events.txt"
CIVIC_INLAY = "common/focus_inlay_windows/HOK_KOR_civic_influence_inlay_window.txt"
CIVIC_GUI = "interface/HOK_KOR_civic_influence.gui"
CIVIC_LEGACY = "common/national_focus/HOK_KOR_civic_legacy_focus.txt"
CIVIC_REMOVED = "KOR_cooperation_with_the_jaebeol"
CIVIC_FOCUS_IDS = frozenset("HOK_KOR_civic_" + suffix for suffix in (
    "industrial_compact", "chaebol_cooperation", "nationalization", "break_monopolies",
    "sunkyong_investment", "samsung_electronics", "goldstar_mass_production", "labor_compact",
    "mass_conscription", "public_accountability", "social_settlement", "public_procurement", "procurement_inspections",
))
CIVIC_VARIABLES = ("HOK_KOR_chaebol_influence", "HOK_KOR_civic_influence",
                   "HOK_KOR_procurement_corruption", "HOK_KOR_institutional_capture")
CIVIC_POLICIES = ("HOK_KOR_policy_cooperation", "HOK_KOR_policy_civic_reform", "HOK_KOR_policy_public_ownership")
CIVIC_BUTTONS = tuple("HOK_KOR_" + suffix for suffix in ("support_chaebol", "suppress_chaebol", "support_civic", "suppress_civic"))


