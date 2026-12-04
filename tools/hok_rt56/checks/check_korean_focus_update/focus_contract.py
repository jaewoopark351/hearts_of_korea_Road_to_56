#20261203_kpopmodder: Preserve check_korean_focus_update focus contract in the legacy public namespace.
def check_focus_contract(current: dict[str, Block], baseline: dict[str, Block], source: dict[str, Block]) -> set[str]:
    # [2026-09-23]_kpopmodder: Keep the original 266+60 contracts separate from the independently checked 134 additions.
    require(len(baseline) == 266 and len(source) == 326 and len(current) == 460, "expected original 266, first-wave 326 and second-wave 460 focuses")
    require(set(baseline) <= set(source) <= set(current), "inherited or first-wave focus IDs changed")
    require(len(set(current) - set(source)) == 134, "expected 134 second-wave focus additions")
    added = set(source) - set(baseline)
    require(len(added) == 60 and all(identifier.startswith(PREFIX) for identifier in added), "expected exactly 60 namespaced additions")
    shortened: set[str] = set()
    for identifier, old in baseline.items():
        old_cost = scalar(old, "cost")
        expected = "5" if old_cost == "10" else old_cost
        require(scalar(current[identifier], "cost") == expected, f"inherited duration changed: {identifier}")
        if old_cost == "10":
            shortened.add(identifier)
    # [2026-09-22]_kpopmodder: The 152-focus batch followed two uncommitted donor reductions, both present in da81530.
    earlier_reductions = {"KOR_the_vanguard_of_asian_democracy", "KOR_stop_moderate_diplomacy"}
    require(earlier_reductions <= shortened and len(shortened - earlier_reductions) == 152,
            "expected the two earlier democratic reductions plus 152 expansion reductions from the Git baseline")
    for identifier in added:
        focus = current[identifier]
        require(scalar(focus, "cost") == "5", f"new focus duration: {identifier}")
        # The generator owns bytes; this independently preserves ordered rewards after ID mapping.
        require(one(focus, "completion_reward") == mapped(one(source[identifier], "completion_reward")), f"new focus reward differs from audited donor: {identifier}")
        for key, value in (("cancel_if_invalid", "yes"), ("continue_if_invalid", "no"), ("available_if_capitulated", "no")):
            require(scalar(focus, key) == value, f"new focus cancellation contract: {identifier}/{key}")
    for identifier, focus in current.items():
        for entry in focus:
            if entry.key == "relative_position_id":
                require(entry.value in current, f"missing layout anchor: {identifier}/{entry.value}")
            if entry.key in ("prerequisite", "mutually_exclusive") and isinstance(entry.value, tuple):
                for target in entry.value:
                    require(target.key == "focus" and target.value in current, f"missing focus relationship: {identifier}/{target.value}")
        if identifier in baseline:
            require(not any(entry.key == "focus" and entry.value in added for parent in children(focus, "prerequisite") for entry in parent), f"new prerequisite inserted into inherited focus: {identifier}")
    for relation in ("relative_position_id", "prerequisite"):
        visiting: set[str] = set()
        finished: set[str] = set()

        def visit(identifier: str) -> None:
            require(identifier not in visiting, f"{relation} cycle at {identifier}")
            if identifier in finished:
                return
            visiting.add(identifier)
            block = current[identifier]
            parents = ([entry.value for entry in block if entry.key == relation] if relation == "relative_position_id"
                       else [entry.value for group in children(block, relation) for entry in group])
            for parent in parents:
                visit(parent)
            visiting.remove(identifier)
            finished.add(identifier)

        for identifier in current:
            visit(identifier)
    # [2026-09-22]_kpopmodder: Preserve this inherited reward and allow only the approved guarded economy-law follow-up.
    identifier = "KOR_independent_party_in_power"
    original_reward = mapped(one(source[identifier], "completion_reward"))
    reward = one(current[identifier], "completion_reward")
    require(reward[:len(original_reward)] == original_reward, "independent-party original reward changed or reordered")
    follow_up = reward[len(original_reward):]
    require(follow_up == parse("""
        if = {
            limit = { OR = { has_idea = civilian_economy has_idea = low_economic_mobilisation } }
            add_ideas = partial_economic_mobilisation
        }
    """), "independent-party reward must append exactly one guarded partial-mobilization effect")
    guard = one(one(follow_up, "if"), "limit")
    eligible = ("civilian_economy", "low_economic_mobilisation")
    unchanged = ("partial_economic_mobilisation", "war_economy", "tot_economic_mobilisation", "other_economy_law")
    for law in eligible + unchanged:
        require(evaluate(guard, {"has_idea": law}) == (law in eligible), f"independent-party economy guard changed: {law}")
    return added


# [2026-09-22]_kpopmodder: The model rejects unsupported predicates rather than assuming engine semantics.
