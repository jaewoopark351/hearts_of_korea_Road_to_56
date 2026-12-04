#20261203_kpopmodder: Preserve check_korean_second_wave shipbuilding mutation checks in the legacy public namespace.
def run_shipbuilding_self_tests() -> None:
    payloads, documents, ancestors = shipbuilding_documents()
    check_shipbuilding_source(payloads)
    check_shipbuilding_semantics(documents, ancestors)
    check_shipbuilding_presentation(payloads, documents)
    check_shipbuilding_references()
    caught = []

    def rejects(label, action):
        try:
            action()
        except (ValueError, KeyError, StopIteration):
            caught.append(label)
        else:
            raise ValueError(f"shipbuilding mutation was not detected: {label}")

    def decision_mutation(location, value):
        return {**documents, SHIPBUILDING_DECISIONS: replace_entry(documents[SHIPBUILDING_DECISIONS],
                (SHIPBUILDING_CATEGORY, SHIPBUILDING_DECISION, *location), value)}

    mutations = (
        ("wrong PP charge", ("cost",), "75"),
        ("pre-focus visibility", ("visible",), parse("always = yes")),
        ("missing focus availability", ("available", "has_completed_focus"), None),
        ("active reuse", ("available", "NOT"), None),
        ("one-time decision", ("fire_only_once",), "yes"),
        ("post-expiry cooldown", ("days_re_enable",), "180"),
        ("wrong timed duration", ("complete_effect", "add_timed_idea", "days"), "90"),
        ("wrong target idea", ("complete_effect", "add_timed_idea", "idea"), SHIPBUILDING_FOCUS),
        ("double PP charge", ("complete_effect",), parse(f"add_political_power = -150 add_timed_idea = {{ idea = {SHIPBUILDING_SPIRIT} days = 180 }}")),
        ("permanent idea removed", ("complete_effect",), parse(f"remove_ideas = {SHIPBUILDING_FOCUS} add_timed_idea = {{ idea = {SHIPBUILDING_SPIRIT} days = 180 }}")),
        ("AI disabled", ("ai_will_do", "factor"), "0"),
    )
    for label, location, value in mutations:
        changed = decision_mutation(location, value)
        rejects(label, lambda changed=changed: check_shipbuilding_semantics(changed, ancestors))
    for archetype in SHIPBUILDING_ARCHETYPES:
        for label, location, value in (
            ("missing hull", ("equipment_bonus", archetype), None),
            ("non-immediate bonus", ("equipment_bonus", archetype, "instant"), None),
            ("wrong cost modifier", ("equipment_bonus", archetype, "build_cost_ic"), "-0.25"),
        ):
            changed = {**documents, SHIPBUILDING_NEW_IDEAS: replace_entry(documents[SHIPBUILDING_NEW_IDEAS],
                       ("ideas", "country", SHIPBUILDING_SPIRIT, *location), value)}
            rejects(f"{label}: {archetype}", lambda changed=changed: check_shipbuilding_semantics(changed, ancestors))
    changed = {**documents, SHIPBUILDING_IDEAS: replace_entry(documents[SHIPBUILDING_IDEAS],
               ("ideas", "country", SHIPBUILDING_FOCUS, "modifier", "industrial_capacity_dockyard"), "0.2")}
    rejects("stale permanent dockyard reward", lambda: check_shipbuilding_semantics(changed, ancestors))
    focus_tree = one(documents[FOCUS_PATH], "focus_tree")
    changed_tree = tuple(Entry(entry.key, entry.op, replace_entry(entry.value, ("completion_reward", "navy_experience"), None))
                         if entry.key == "focus" and scalar(entry.value, "id") == SHIPBUILDING_FOCUS else entry
                         for entry in focus_tree)
    changed = {**documents, FOCUS_PATH: replace_entry(documents[FOCUS_PATH], ("focus_tree",), changed_tree)}
    rejects("lost existing navy XP", lambda: check_shipbuilding_semantics(changed, ancestors))
    changed = {**documents, SHIPBUILDING_DECISIONS: replace_entry(documents[SHIPBUILDING_DECISIONS],
               (SHIPBUILDING_CATEGORY, "KOR_vision_1950_step_1", "complete_effect", "navy_experience"), "1")}
    rejects("legacy milestone reward drift", lambda: check_shipbuilding_semantics(changed, ancestors))
    locale = SHIPBUILDING_LOCALES[0]
    rejects("missing English key", lambda: check_shipbuilding_presentation(
        {**payloads, locale: re.sub(rb"(?m)^ " + SHIPBUILDING_SPIRIT.encode() + rb"_desc:[^\r\n]*\r?\n?", b"", payloads[locale])}, documents))
    rejects("English Korean placeholder", lambda: check_shipbuilding_presentation(
        {**payloads, locale: read_shipbuilding_source(locale)}, documents))
    rejects("missing locale BOM", lambda: check_shipbuilding_presentation({**payloads, locale: payloads[locale][3:]}, documents))
    sprite_doc = documents[SHIPBUILDING_GFX]
    registry = one(sprite_doc, "spriteTypes")
    broken = (Entry(registry[0].key, registry[0].op, replace_entry(registry[0].value, ("texturefile",), "gfx/missing.dds")), *registry[1:])
    rejects("missing local sprite texture", lambda: check_shipbuilding_presentation(payloads,
        {**documents, SHIPBUILDING_GFX: replace_entry(sprite_doc, ("spriteTypes",), broken)}))
    texture = next(iter(SHIPBUILDING_SPRITES.values()))
    rejects("invalid DDS dimensions", lambda: check_shipbuilding_presentation(
        {**payloads, texture: payloads[texture][:12] + struct.pack("<I", 99) + payloads[texture][16:]}, documents))
    rejects("missing runtime output", lambda: check_shipbuilding_source({relative: data for relative, data in payloads.items() if relative != texture}))
    rejects("output hash drift", lambda: check_shipbuilding_source({**payloads, locale: payloads[locale] + b"# unreviewed mutation\n"}))
    print(f"PASS emergency shipbuilding mutation self-test: {len(caught)} bounded regressions rejected; exact current positive fixture accepted; no production writes")
    print("SCOPED STATIC ONLY: semantic mutations do not execute the engine or prove AI, expiry, save, DLC or multiplayer behaviour.")


#20261031_kpopmodder: Validate the selected native DLC systems against ordered runtime blocks and the port's geography.
