#20261203_kpopmodder: Preserve check_korean_second_wave expected sources in the legacy public namespace.
def runtime_paths() -> tuple[str, ...]:
    return tuple(dict.fromkeys((*SECOND_WAVE_RUNTIME_PATHS, *material_cycle_lock()["runtime_text"])))


def previous_prose_source(relative: str) -> bytes:
    if relative in material_cycle_lock()["runtime_text"]:
        return read_material_cycle_source(relative)
    #20260926_kpopmodder: Compare the revised prose against its own immutable source before regional adaptation.
    if relative in localisation_update_lock()["runtime_text"]:
        return read_localisation_source(relative)
    return read_policy_source(relative) if relative in policy_update_lock()["runtime_text"] else read_second_wave_source(relative)


def selected_source(relative: str) -> bytes:
    if relative in prose_update_lock()["runtime_text"]:
        return read_prose_source(relative)
    return previous_prose_source(relative)


def expected_payload(relative: str) -> bytes:
    from korean_second_wave_geography import apply_second_wave_geography
    data = selected_source(relative)
    if relative == FOCUS_PATH:
        data = apply_post_migration_fixes(relative, replace_tokens(data, {**PROVINCE_ID_MAP, **STATE_ID_MAP}))
    if relative.endswith(".gfx"):
        data = data.replace(DONOR_OVERLAY.encode(), SHINE_OVERLAY.encode())
    return apply_second_wave_geography(relative, data)


def expected_script(relative: str, *, prerequisite_update: bool = True, royal_update: bool = True) -> Block:
    # [2026-09-23]_kpopmodder: Reconstruct geography with an independent ordered-AST algorithm, not the generator's text replacements.
    from korean_second_wave_geography import DECISION_PATH, FOCUS_IDS, HW_FOCUS_IDS, STATE_GROUPS, STRONGHOLD_GROUPS
    require(STATE_GROUPS == {328: (328, 941), 714: (714, 944, 945), 717: (717, 942, 943)}, "unreviewed M policy geography contract")
    require(STRONGHOLD_GROUPS == {716: (716,), 745: (745,), 328: (328, 941), 717: (717, 942, 943),
                                 714: (714, 944, 945), 761: (761,), 715: (715, 946), 610: (610, 947)},
            "unreviewed H whole-region stronghold contract")
    #20260923_kpopmodder: Layer only the immutable reviewed cost update over the unchanged second-wave source contracts.
    data = selected_source(relative)
    if relative == FOCUS_PATH:
        data = apply_post_migration_fixes(relative, replace_tokens(data, {**PROVINCE_ID_MAP, **STATE_ID_MAP}))
    if relative.endswith(".gfx"):
        data = data.replace(DONOR_OVERLAY.encode(), SHINE_OVERLAY.encode())
    source = parse(data.decode("utf-8-sig"))

    def policy(block: Block) -> Block:
        result = []
        for entry in block:
            if entry.key.isdigit() and int(entry.key) in STATE_GROUPS and isinstance(entry.value, tuple):
                result.extend(Entry(str(state), entry.op, entry.value) for state in STATE_GROUPS[int(entry.key)])
            elif entry.key == "state" and isinstance(entry.value, str) and entry.value.isdigit() and int(entry.value) in STATE_GROUPS:
                result.extend(Entry(entry.key, entry.op, str(state)) for state in STATE_GROUPS[int(entry.value)])
            else:
                result.append(Entry(entry.key, entry.op, policy(entry.value)) if isinstance(entry.value, tuple) else entry)
        return tuple(result)

    def stronghold(block: Block) -> Block:
        result = []
        for entry in block:
            if entry.key == "AND" and isinstance(entry.value, tuple) and len(entry.value) == 2:
                owner, control = entry.value
                if owner.key == "owns_state" and control.key == "has_full_control_of_state" and owner.value == control.value and str(owner.value).isdigit() and int(owner.value) in STRONGHOLD_GROUPS:
                    result.append(Entry("AND", "=", tuple(item for state in STRONGHOLD_GROUPS[int(owner.value)]
                                  for item in (Entry("owns_state", "=", str(state)), Entry("has_full_control_of_state", "=", str(state))))))
                    continue
            result.append(Entry(entry.key, entry.op, stronghold(entry.value)) if isinstance(entry.value, tuple) else entry)
        return tuple(result)

    if relative == FOCUS_PATH:
        #20261005_kpopmodder: Add only the frozen decision notice to the independent ordered focus contract.
        tooltip = focus_tooltip_update_lock()
        require((tooltip["path"], tooltip["focus_id"], tooltip["decision_id"]) ==
                (FOCUS_PATH, MATERIAL_FOCUS, MATERIAL_DECISION), "unreviewed focus-tooltip overlay target")
        tree = []
        for entry in one(source, "focus_tree"):
            if entry.key == "focus" and isinstance(entry.value, tuple):
                identifier = scalar(entry.value, "id")
                body = policy(entry.value) if identifier in FOCUS_IDS else stronghold(entry.value) if identifier in HW_FOCUS_IDS else entry.value
                if identifier == MATERIAL_FOCUS:
                    body = replace_entry(body, ("completion_reward",), one(body, "completion_reward") +
                                         (Entry("unlock_decision_tooltip", "=", MATERIAL_DECISION),))
                #20261010_kpopmodder: Layer the six entry edits after the independent geography and decision-notice contracts.
                if prerequisite_update:
                    body = focus_prerequisite_contract(body)
                #20261010_kpopmodder: Apply the reviewed royal delta after retaining every earlier gameplay and geography layer.
                if royal_update:
                    body = royal_focus_contract(body)
                tree.append(Entry(entry.key, entry.op, body))
            else:
                tree.append(entry)
        return replace_entry(source, ("focus_tree",), tuple(tree))
    if relative == ROYAL_IDEA_PATH and royal_update:
        ideas = one(one(source, "ideas"), "country")
        revised = tuple(Entry(entry.key, entry.op, royal_idea_contract(entry.key, entry.value))
                        if isinstance(entry.value, tuple) else entry for entry in ideas)
        return replace_entry(source, ("ideas", "country"), revised)
    return policy(source) if relative == DECISION_PATH else source


#20261010_kpopmodder: Separate the intentional entry-gate changes from prior rewards, geography, layout and tooltip contracts.
