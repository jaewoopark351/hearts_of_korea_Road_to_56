#20261203_kpopmodder: Preserve check_korean_second_wave prerequisite mutation checks in the legacy public namespace.
def prerequisite_mutation_checks(groups, rejects, focus_mutation) -> None:
    #20261010_kpopmodder: Reject lost mining conjunctions, retained obsolete gates and changes outside the six-entry delta.
    mining = groups["focus"][PREREQUISITE_MINING]
    mining_parents = children(mining, "prerequisite")
    def mining_or(body: Block) -> Block:
        merged = tuple(entry for relation in children(body, "prerequisite") for entry in relation)
        result, inserted = [], False
        for entry in body:
            if entry.key == "prerequisite":
                if not inserted:
                    result.append(Entry("prerequisite", "=", merged))
                    inserted = True
            else:
                result.append(entry)
        return tuple(result)
    collapsed = focus_mutation(PREREQUISITE_MINING, mining_or)
    rejects("mining AND parents collapsed into OR", lambda: check_focus_prerequisite_update(collect(collapsed)))
    missing_mining = focus_mutation(PREREQUISITE_MINING, lambda body: tuple(
        entry for entry in body if entry != Entry("prerequisite", "=", mining_parents[1])))
    rejects("mining second parent removed", lambda: check_focus_prerequisite_update(collect(missing_mining)))
    for identifier, removed in PREREQUISITE_REMOVALS.items():
        stale_gate = focus_mutation(identifier, lambda body, removed=removed: replace_entry(
            body, ("available",), one(body, "available") + parse(f"has_completed_focus = {removed}")))
        rejects(f"obsolete entry gate restored: {identifier}",
                lambda stale_gate=stale_gate: check_focus_prerequisite_update(collect(stale_gate)))
    liaison = "HOK_KOR_nrsc_interservice_liaison"
    lost_coup = focus_mutation(liaison, lambda body: replace_entry(
        body, ("available",), parse("has_government = fascism has_civil_war = no")))
    rejects("liaison coup gate removed", lambda: check_focus_prerequisite_update(collect(lost_coup)))
    occupation = "HOK_KOR_nrsc_military_administration"
    lost_control = focus_mutation(occupation, lambda body: replace_entry(body, ("available",),
        parse("has_government = fascism has_civil_war = no has_completed_focus = KOR_establishment_of_the_national_salvation_army")))
    rejects("occupation actual non-core control gate removed", lambda: check_focus_prerequisite_update(collect(lost_control)))
    for gate, later in PREREQUISITE_LATER_GATES.items():
        for identifier in later:
            relaxed = focus_mutation(identifier, lambda body, gate=gate: replace_entry(body, ("available",), tuple(
                entry for entry in one(body, "available") if entry != Entry("has_completed_focus", "=", gate))))
            rejects(f"later policy gate removed: {identifier}",
                    lambda relaxed=relaxed: check_focus_prerequisite_update(collect(relaxed)))
    reward_drift = focus_mutation(PREREQUISITE_MINING, lambda body: replace_entry(body, ("completion_reward",), parse("add_political_power = 1")))
    rejects("prerequisite update mining reward drift", lambda: check_focus_prerequisite_update(collect(reward_drift)))



