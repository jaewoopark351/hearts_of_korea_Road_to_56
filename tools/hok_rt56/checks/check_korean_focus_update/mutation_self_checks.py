#20261203_kpopmodder: Preserve check_korean_focus_update mutation self checks in the legacy public namespace.
def replace_entry(block: Block, path: tuple[str, ...], value: str | Block | None) -> Block:
    """Change one in-memory fixture only; no files are written by mutation tests."""
    require(sum(entry.key == path[0] for entry in block) == 1, f"ambiguous mutation path {path}")
    result = []
    for entry in block:
        if entry.key != path[0]:
            result.append(entry)
        elif len(path) > 1:
            require(isinstance(entry.value, tuple), f"non-block mutation path {path}")
            result.append(Entry(entry.key, entry.op, replace_entry(entry.value, path[1:], value)))
        elif value is not None:
            result.append(Entry(entry.key, entry.op, value))
    return tuple(result)


def run_self_tests() -> None:
    # [2026-09-22]_kpopmodder: Fail if a guard regression survives; fixtures are immutable in-memory copies.
    focuses = focus_blocks(read_historical(ROOT / FOCUS_PATH))
    baseline = focus_blocks(parse(read_source_file(FOCUS_PATH, updated=False).decode("utf-8-sig")))
    source = focus_blocks(parse(read_source_file(FOCUS_PATH, updated=True).decode("utf-8-sig")))
    added = check_focus_contract(focuses, baseline, source)
    plans = named(read(ROOT / AI_PATH))
    check_ai(plans, focuses, added)
    decisions = {identifier: body for relative in DECISION_PATHS for category in named(read(ROOT / relative)).values() for identifier, body in named(category).items()}
    ideas = {identifier: body for relative in IDEA_PATHS for identifier, body in named(one(one(read(ROOT / relative), "ideas"), "country")).items()}
    events = {scalar(body, "id"): body for body in children(read(ROOT / EVENT_PATH), "country_event")}
    check_regional_projects(decisions)
    check_allied_projects(decisions)
    check_school(focuses["HOK_KOR_technical_civic_schools"])
    check_ideas(ideas)
    check_consent_events(events, ideas)
    caught = []

    def rejects(label, action):
        try:
            action()
        except (ValueError, KeyError, StopIteration):
            caught.append(label)
        else:
            raise ValueError(f"mutation was not detected: {label}")

    regional = "HOK_KOR_gangwon_industry_project"
    mutations = (
        ("regional ownership guard", ("available", "1144", "is_owned_by"), None),
        ("regional control guard", ("available", "1144", "is_fully_controlled_by"), None),
        ("regional completion space guard", ("remove_effect", "if", "limit", "1144", "free_building_slots"), None),
        ("regional mapped highlight", ("highlight_states", "highlight_state_targets", "state"), "1029"),
        ("regional repeatability", ("fire_only_once",), "yes"),
        ("regional cancellation reward", ("cancel_effect",), parse("add_political_power = 150")),
        ("regional duplicate construction reward", ("remove_effect", "if", "1144", "add_building_construction", "level"), "2"),
        ("regional political-power cost", ("cost",), "75"),
        ("regional factory availability gate", ("available",), one(decisions[regional], "available") + parse("num_of_civilian_factories_available_for_projects > 4")),
    )
    for label, path, value in mutations:
        changed = {**decisions, regional: replace_entry(decisions[regional], path, value)}
        rejects(label, lambda changed=changed: check_regional_projects(changed))
    charged = decisions[regional] + parse("modifier = { civilian_factory_use = 5 }")
    rejects("regional factory charge", lambda: check_regional_projects({**decisions, regional: charged}))
    ally = "HOK_KOR_finance_allied_industry"
    locked = replace_entry(decisions[ally], ("available",), one(decisions[ally], "available") + parse("NOT = { has_country_flag = HOK_KOR_industrial_project_completed }"))
    rejects("allied historical flag lock", lambda: check_allied_projects({**decisions, ally: locked}))
    charged_ally = decisions[ally] + parse("modifier = { civilian_factory_use = 2 }")
    rejects("allied factory charge", lambda: check_allied_projects({**decisions, ally: charged_ally}))
    gated_ally = replace_entry(decisions[ally], ("available",), one(decisions[ally], "available") + parse("num_of_civilian_factories_available_for_projects > 1"))
    rejects("allied factory availability gate", lambda: check_allied_projects({**decisions, ally: gated_ally}))
    cheap_ally = replace_entry(decisions[ally], ("cost",), "75")
    rejects("allied stale political-power cost", lambda: check_allied_projects({**decisions, ally: cheap_ally}))
    school = replace_entry(focuses["HOK_KOR_technical_civic_schools"], ("completion_reward", "if", "limit", "919", "is_fully_controlled_by"), None)
    rejects("school completion ownership loss", lambda: check_school(school))
    first = sorted(added)[0]
    duration = {**focuses, first: replace_entry(focuses[first], ("cost",), "10")}
    rejects("new focus duration", lambda: check_focus_contract(duration, baseline, source))
    defense = "HOK_KOR_historical_defense_plan"
    bad_abort = {**plans, defense: replace_entry(plans[defense], ("abort",), parse("always = no"))}
    rejects("AI support never aborts", lambda: check_ai(bad_abort, focuses, added))
    workforce = "HOK_KOR_workforce_2"
    bad_reward = {**ideas, workforce: replace_entry(ideas[workforce], ("modifier", "production_factory_efficiency_gain_factor"), "0.20")}
    rejects("stale workforce reward", lambda: check_ideas(bad_reward))
    for suffix in ("accountable_administration_idea", "public_accounts_idea"):
        identifier = PREFIX + suffix
        stale = {**ideas, identifier: replace_entry(ideas[identifier], ("modifier", "political_power_gain"), "0.25")}
        rejects(f"stale flat political-power reward {suffix}", lambda stale=stale: check_ideas(stale))
    upgraded = PREFIX + "public_accounts_idea"
    lost_stability = {**ideas, upgraded: replace_entry(ideas[upgraded], ("modifier", "stability_factor"), None)}
    rejects("upgraded administration loses stability", lambda: check_ideas(lost_stability))
    customs = "HOK_KOR_democratic_expansion.1"
    options = children(events[customs], "option")
    changed_option = replace_entry(options[0], ("if", "add_timed_idea", "days"), "7300")
    changed_event = tuple(Entry(entry.key, entry.op, changed_option) if entry.key == "option" and entry.value == options[0] else entry for entry in events[customs])
    rejects("treaty duration drift", lambda: check_consent_events({**events, customs: changed_event}, ideas))
    print(f"PASS mutation self-test: {len(caught)} regressions rejected; positive fixtures accepted; no production writes")


