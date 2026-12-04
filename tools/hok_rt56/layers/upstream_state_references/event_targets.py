#20261203_kpopmodder: Preserve upstream_state_references event targets in the legacy public namespace.
def _indochina_acceptance_guard() -> list[str]:
    #20261108_kpopmodder: Recheck the request's colonial owner and all nine states at acceptance, so a stale window cannot seize third-party land.
    lines = ["OR = {"]
    for holder in ("FRA", "VIN", "FRI"):
        lines.append(f"\t{holder} = {{")
        if holder != "FRA":
            lines.append("\t\tis_subject_of = FRA")
        for state in (670, 671, 286, 741, 924, 925, 926, 927, 928):
            lines.extend((f"\t\towns_state = {state}", f"\t\thas_full_control_of_state = {state}"))
        lines.append("\t}")
    lines.append("}")
    return lines


def _guard_indochina_acceptance(text: str) -> str:
    option = _unique(parse(text), lambda n: n.block and n.key == "option" and
        any(c.key == "name" and c.value == "kor_events.62.a" for c in n.children), "Indochina acceptance option")
    effects = [n for n in option.children if n.block and n.key in {"VIN", "KOR"}]
    if [n.key for n in effects] != ["VIN", "KOR"] or any(n.key == "available" for n in option.children):
        raise ValueError("Indochina acceptance: unexpected original effect order/availability")
    start, end = effects[0].start, effects[-1].end
    indent = _indent(text, start)
    nl = _newline(text)
    original = text[start:end].splitlines()
    nested = ["\t" + (line if index == 0 else line[len(indent):]) for index, line in enumerate(original)]
    guard = _indochina_acceptance_guard()
    lines = ["#20261108_kpopmodder: Recheck colonial ownership, full control and the French subject relation before transferring the region.",
        "trigger = {", *["\t" + line for line in guard], "}",
        "if = {", "\tlimit = {", *["\t\t" + line for line in guard], "\t}", *nested, "}"]
    replacement = nl.join(line if index == 0 else indent + line for index, line in enumerate(lines))
    return text[:start] + replacement + text[end:]


def _event_references(text: str) -> str:
    def indochina(block: str) -> str:
        block = _expand_lists(block, ("transfer_state",), (671, 286, 741, 670), (924, 925, 926, 927, 928), 1)
        # Retain the original federation-core policy for Laos/Cambodia only;
        # the Vietnamese successor states already have VIN cores in RT56.
        block = _expand_cores(block, "VIN", 741, (924, 925, 926))
        return _guard_indochina_acceptance(block)
    text = _edit_block(text, "kor_events.62", indochina)
    def malaya(block: str) -> str:
        nodes = parse(block)
        mal = _unique(nodes, lambda n: n.block and n.key == "MAL", "Malaya acceptance")
        anchor = _unique(mal.children, lambda n: not n.block and n.key == "set_cosmetic_tag", "Malaya cosmetic tag")
        indent = _indent(block, anchor.start)
        nl = _newline(block)
        lines = [
            "#20261108_kpopmodder: Transfer only the British-controlled RT56 Singapore state; Penang is already in MAL-owned Kedah.",
            "if = {", "\tlimit = { 336 = { is_owned_by = ENG is_core_of = MAL is_fully_controlled_by = ENG } }",
            "\ttransfer_state = 336", "}",
        ]
        addition = nl.join(indent + line for line in lines) + nl + indent
        return block[:anchor.start] + addition + block[anchor.start:]
    return _edit_block(text, "kor_events.63", malaya)


