#20261203_kpopmodder: Preserve check_korean_second_wave civic mutation checks in the legacy public namespace.
def run_civic_self_tests() -> None:
    payloads, current = civic_documents()
    check_civic_update(payloads, current)
    caught = []
    def rejects(label, action):
        try:
            action()
        except (ValueError, KeyError, StopIteration, UnicodeError):
            caught.append(label)
        else:
            raise ValueError(f"civic mutation was not detected: {label}")
    def mutation(relative, path, value):
        return {**current, relative: replace_entry(current[relative], path, value)}
    for variable in CIVIC_VARIABLES:
        clamps = children(named(current[CIVIC_EFFECTS])["HOK_KOR_sync_civic_state"], "clamp_variable")
        index = CIVIC_VARIABLES.index(variable)
        changed = list(named(current[CIVIC_EFFECTS])["HOK_KOR_sync_civic_state"])
        changed[index] = Entry("clamp_variable", "=", replace_entry(clamps[index], ("max",), "101"))
        rejects("clamp-" + variable, lambda changed=changed: check_civic_semantics(mutation(CIVIC_EFFECTS, ("HOK_KOR_sync_civic_state",), tuple(changed))))
    for path, value, label in (
        (("HOK_KOR_initialize_civic_system", "if", "limit"), parse("tag = KOR"), "once-only-init"),
        (("HOK_KOR_select_chaebol_cooperation", "if", "limit"), parse("always = yes"), "policy-scope"),
        (("HOK_KOR_support_chaebol", "if", "add_political_power"), "-25", "gui-cost"),
        (("HOK_KOR_legacy_cooperation_adjustment", "if", "limit"), parse("tag = KOR"), "legacy-repeat"),
    ):
        rejects(label, lambda path=path, value=value: check_civic_semantics(mutation(CIVIC_EFFECTS, path, value)))
    for callback in ("on_startup", "on_monthly_KOR"):
        rejects("country-scope-" + callback, lambda callback=callback: check_civic_semantics(mutation(CIVIC_ACTIONS, ("on_actions", callback, "effect"), parse("HOK_KOR_monthly_civic_update = yes"))))
    rejects("legacy-rewards", lambda: check_civic_semantics(mutation(CIVIC_LEGACY, ("shared_focus", "completion_reward"), parse("add_political_power = 150"))))
    rejects("legacy-playable", lambda: check_civic_semantics(mutation(CIVIC_LEGACY, ("shared_focus", "available"), parse("always = yes"))))
    rejects("inlay-country-leak", lambda: check_civic_semantics(mutation(CIVIC_INLAY, ("HOK_KOR_civic_influence_inlay_window", "visible"), parse("always = yes"))))
    for identifier in CIVIC_BUTTONS:
        rejects("decision-cost-" + identifier, lambda identifier=identifier: check_civic_semantics(mutation(CIVIC_DECISIONS, ("HOK_KOR_civic_balance", identifier, "cost"), "0")))
    rejects("inlay-position", lambda: check_civic_semantics(mutation(FOCUS_PATH, ("focus_tree", "inlay_window", "position"), parse("x = 0 y = 0"))))
    rejects("missing-decision", lambda: check_civic_semantics(mutation(CIVIC_DECISIONS, ("HOK_KOR_civic_balance", "HOK_KOR_support_civic"), None)))
    for relative in (CIVIC_EVENTS, CIVIC_GUI, "interface/HOK_KOR_civic_focus.gfx", FOCUS_PATH):
        changed = {**current, relative: current[relative] + parse("unexpected_civic_regression = yes")}
        rejects("ordered-AST-" + relative, lambda changed=changed: check_civic_source(payloads, changed))
    locale = "localisation/korean/HOK_KOR_civic_ui_l_korean.yml"
    rejects("locale-header", lambda: check_civic_presentation({**payloads, locale: payloads[locale][3:]}, current))
    english = "localisation/english/HOK_KOR_civic_ui_l_english.yml"
    rejects("english-output-drift", lambda: check_civic_source({**payloads, english: payloads[english] + b"# unexpected English mutation\n"}, current))
    asset = next(relative for relative in payloads if relative.endswith(".dds"))
    rejects("asset-source", lambda: check_civic_source({**payloads, asset: payloads[asset][:-1] + bytes([payloads[asset][-1] ^ 1])}, current))
    rejects("missing-path", lambda: check_civic_source({relative: data for relative, data in payloads.items() if relative != asset}, current))
    print(f"PASS civic mutation self-test: {len(caught)} regressions rejected; exact immutable-source fixture accepted; no production writes")
    print("SCOPED STATIC ONLY: 472 playable focuses and one legacy lookup; 13 decisions, 20 country spirits, 11 events; lifecycle/scope/presentation contracts only. Historical aggregate assertions remain enforced; no engine, UI, progression, save, AI or multiplayer proof.")


