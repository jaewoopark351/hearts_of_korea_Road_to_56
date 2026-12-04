#20261203_kpopmodder: Preserve check_korean_focus_update ai contract in the legacy public namespace.
def ai_context(**overrides) -> dict:
    context = dict(rule="DEFAULT", is_historical_focus_on="yes", has_government="democratic",
                   has_defensive_war="yes", is_subject="no", is_in_faction="no", is_faction_leader="yes",
                   completed={"KOR_president_kim_gu", "KOR_national_unity", "KOR_expend_military_budget"},
                   flags={"kor_triumph_for_the_manchuria_flag"})
    context.update(overrides)
    return context


def check_ai(plans: dict[str, Block], focuses: dict[str, Block], added: set[str]) -> None:
    expected = {"KOR_historical_plan", "HOK_KOR_historical_defense_plan", "HOK_KOR_historical_asian_union_formation_plan", "HOK_KOR_historical_asian_cooperation_plan"}
    require(set(plans) == expected, "expected one historical plan and three support plans")
    basic = plans["KOR_historical_plan"]
    order = [entry.key for entry in one(basic, "ai_national_focuses")]
    require(len(order) == len(set(order)) == 106 and set(order) <= set(focuses), "historical AI focus list must contain 106 unique existing focuses")
    seen: set[str] = set()
    for identifier in order:
        focus = focuses[identifier]
        for alternatives in children(focus, "prerequisite"):
            require(any(entry.value in seen for entry in alternatives), f"historical AI unmet prerequisite ordering: {identifier}")
        require(not any(entry.value in seen for group in children(focus, "mutually_exclusive") for entry in group), f"historical AI mutually-exclusive selections: {identifier}")
        seen.add(identifier)
    zeros = one(basic, "focus_factors")
    require({entry.key: entry.value for entry in zeros} == {"HOK_KOR_flexible_production_lines": "0", "HOK_KOR_foreign_aircraft_designs": "0"}, "historical AI policy choices changed")
    positive = set(order)
    for identifier, plan in plans.items():
        if identifier == "KOR_historical_plan":
            continue
        for entry in one(plan, "focus_factors"):
            require(entry.key in focuses and float(entry.value) > 0, f"unresolved/nonpositive support focus: {identifier}/{entry.key}")
            positive.add(entry.key)
        require(scalar(one(plan, "allowed"), "original_tag") == "KOR", f"support plan country gate: {identifier}")
        enable, abort = one(plan, "enable"), one(plan, "abort")
        require(one(one(abort, "NOT"), "AND") == enable, f"support plan abort is not the inverse of enable: {identifier}")
        context = ai_context()
        if identifier.endswith("cooperation_plan"):
            context["completed"].add("KOR_founding_of_the_asian_union")
        require(evaluate(enable, context), f"positive AI case rejected: {identifier}")
        cases = [dict(has_government="fascism"), dict(rule="FASCIST"), dict(is_historical_focus_on="no"),
                 dict(completed=context["completed"] - {"KOR_president_kim_gu"})]
        if identifier.endswith("defense_plan"):
            cases += [dict(has_defensive_war="no"), dict(completed=context["completed"] - {"KOR_national_unity"}),
                      dict(completed=context["completed"] | {"KOR_call_up_the_rokrf", "KOR_homeland_defence_special_act"})]
        elif identifier.endswith("formation_plan"):
            cases += [dict(is_subject="yes"), dict(is_in_faction="yes"), dict(flags=set()),
                      dict(completed=context["completed"] | {"KOR_founding_of_the_asian_union"}),
                      dict(completed=context["completed"] | {"KOR_liberation_of_the_europe"})]
        else:
            cases += [dict(is_subject="yes"), dict(is_faction_leader="no"),
                      dict(completed=context["completed"] - {"KOR_founding_of_the_asian_union"}),
                      dict(completed=context["completed"] | {entry.key for entry in one(plan, "focus_factors")})]
        for overrides in cases:
            negative = {**context, **overrides}
            require(not evaluate(enable, negative) and evaluate(abort, negative), f"blocked AI condition not enforced: {identifier}/{overrides}")
        explicit = {**context, "rule": "DEMOCRATIC", "is_historical_focus_on": "no"}
        require(evaluate(enable, explicit) and not evaluate(abort, explicit), f"explicit democratic rule blocked: {identifier}")
    require(len(positive) == 118 and len(positive & added) == 53, "historical AI target coverage must be 118 total / 53 additions")
    start, stop = order.index("KOR_strengthen_government_support"), order.index("KOR_national_unity")
    require(stop - start - 1 == 12 and all(scalar(focuses[item], "cost") == "5" for item in order[start + 1:stop]), "government-support interval must retain twelve 35-day focuses")


