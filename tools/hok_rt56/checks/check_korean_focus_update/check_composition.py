#20261203_kpopmodder: Preserve check_korean_focus_update check composition in the legacy public namespace.
def run_checks() -> None:
    focus_doc = read_historical(ROOT / FOCUS_PATH)
    focuses = focus_blocks(focus_doc)
    baseline = focus_blocks(parse(read_source_file(FOCUS_PATH, updated=False).decode("utf-8-sig")))
    source = focus_blocks(parse(read_source_file(FOCUS_PATH, updated=True).decode("utf-8-sig")))
    added = check_focus_contract(focuses, baseline, source)
    check_ai(named(read(ROOT / AI_PATH)), focuses, added)
    ideas = {}
    counts = []
    for relative in IDEA_PATHS:
        definitions = named(one(one(read(ROOT / relative), "ideas"), "country"))
        counts.append(len(definitions))
        require(not ideas.keys() & definitions.keys(), "duplicate new idea")
        ideas.update(definitions)
    require(counts == [11, 12, 6], "expected industrial/military/democratic ideas 11/12/6")
    check_icon_assets(focuses, added, ideas)
    decisions, category_definitions, category_consumers = {}, {}, set()
    for relative in DECISION_PATHS:
        for category, body in named(read(ROOT / relative)).items():
            category_consumers.add(category)
            entries = named(body)
            require(not decisions.keys() & entries.keys(), "duplicate new decision")
            decisions.update(entries)
        category_definitions.update(named(read(ROOT / relative.replace("common/decisions/", "common/decisions/categories/"))))
    require(len(decisions) == 10 and len(category_definitions) == 3 and category_consumers == set(category_definitions), "decision/category closure must be 10/3")
    event_blocks = children(read(ROOT / EVENT_PATH), "country_event")
    events = {scalar(event, "id"): event for event in event_blocks}
    require(len(events) == len(event_blocks) == 6 and set(events) == {f"HOK_KOR_democratic_expansion.{number}" for number in range(1, 7)}, "expected six unique expansion events")
    require(all(scalar(event, "is_triggered_only") == "yes" for event in events.values()), "expansion event can fire unsolicited")
    relation = named(read(ROOT / "common/modifiers/HOK_KOR_democratic_expansion.txt"))
    require(set(relation) == {"HOK_KOR_asian_license_relation"}, "unexpected expansion relation modifier")
    check_regional_projects(decisions)
    check_school(focuses["HOK_KOR_technical_civic_schools"])
    check_allied_projects(decisions)
    check_ideas(ideas)
    check_consent_events(events, ideas)
    blocks = [focuses[identifier] for identifier in added] + list(ideas.values()) + list(decisions.values()) + list(category_definitions.values()) + list(events.values())
    groups = {"focus": (added, "common/national_focus"), "idea": (set(ideas), "common/ideas"),
              "decision": (set(decisions), "common/decisions"), "category": (set(category_definitions), "common/decisions/categories"),
              "event": (set(events), "events"), "modifier": (set(relation), "common/modifiers"),
              "AI": (set(named(read(ROOT / AI_PATH))) - {"KOR_historical_plan"}, "common/ai_strategy_plans")}
    check_new_id_collisions(groups, set(FOCUS_UPDATE_PATHS))
    check_reference_closure(focuses, added, ideas, decisions, category_definitions, events, relation, blocks)
    print("PASS Korean update: 266+60 focuses / 2 earlier + 152 expansion durations / 106+3 AI plans; reference and new-ID closure")
    print("PASS Korean contracts: 29 ideas / 10 decisions / 3 categories / 6 events; regional, civic-school, aid and bilateral guards")
    print("PASS Korean icons: exact 60 focus / 29 idea mappings; 89 BGRA32 DDS hashes; 149 unique sprites and local mask/shared shine closure")
    print("STATIC ONLY: These checks do not prove engine evaluation, decision repetition, AI timing, icon rendering, or gameplay.")


