#20261203_kpopmodder: Preserve upstream_state_references focus targets in the legacy public namespace.
def _korean_focus_references(text: str) -> str:
    def haeju(block: str) -> str:
        candidates = [n for n in walk(parse(block)) if n.block and n.key == "1144" and
            any(c.key == "province" and c.value == "13540" for c in walk(n.children))]
        if len(candidates) != 1:
            raise ValueError("Haeju fort: expected one old Gangwon scope")
        node = candidates[0]
        original = block[node.start:node.end]
        replacement = _replace_once(original, "1144", "917", "Haeju state")
        replacement = _replace_once(replacement, "province = 13540", "province = 13559", "Haeju coastal province")
        replacement = ("#20261108_kpopmodder: Keep Haeju's three coastal-fort levels at its actual coastal province."
            + _newline(block) + _indent(block, node.start) + replacement)
        return _splice(block, [(node.start, node.end, replacement)])
    text = _edit_block(text, "KOR_port_fortification", haeju)
    text = _edit_block(text, "KOR_fall_of_the_sun", lambda b:
        _expand_lists(b, ("controls_state",), (282, 528, 529, 530, 531, 532, 533, 534, 535, 536), JAPAN_ADDITIONS, 1))
    def indochina(block: str) -> str:
        block = _expand_lists(block, ("has_full_control_of_state",), (670, 671, 286, 741), (924, 925, 926, 927, 928), 1)
        vin = _unique(parse(block), lambda n: n.block and n.key == "VIN" and
            any(c.key == "is_subject_of" and c.value == "FRA" for c in n.children), "Vietnam colonial alternative")
        if vin.parent is None or vin.parent.key != "OR":
            raise ValueError("Indochina request: unexpected colonial alternatives")
        lines = ["#20261108_kpopmodder: Support RT56's existing French Indochina subject without weakening its territorial checks.",
            "FRI = {", "\tis_subject_of = FRA"]
        for state in (670, 671, 286, 741, 924, 925, 926, 927, 928):
            lines.extend((f"\towns_state = {state}", f"\thas_full_control_of_state = {state}"))
        lines.append("}")
        return _splice(block, [_insert_after_line(block, vin, lines)])
    text = _edit_block(text, "KOR_freedom_to_indochina", indochina)
    return text


