#20261203_kpopmodder: Preserve upstream_state_references border targets in the legacy public namespace.
def _japanese_korean_fort(text: str) -> str:
    def fort(block: str) -> str:
        targets = [n for n in walk(parse(block)) if n.block and n.key == "add_building_construction" and
            any(c.key == "1003" or (c.key == "id" and c.value == "1003") for c in walk(n.children))]
        if len(targets) != 1:
            raise ValueError("Japanese Korean fort: expected one Haeju grant")
        grant = targets[0]
        if grant.parent is None or grant.parent.key != "527":
            raise ValueError("Japanese Korean fort: Haeju grant no longer under Pyongyang")
        provinces = _unique(grant.children, lambda n: n.block and n.key == "province", "Pyongyang fort provinces")
        ids = [(n.key, n.value) for n in provinces.children]
        if ids != [("id", "4052"), ("id", "1003")]:
            raise ValueError(f"Japanese Korean fort: unexpected province pool {ids}")
        haeju = provinces.children[1]
        line_start = block.rfind("\n", 0, haeju.start) + 1
        line_end = block.find("\n", haeju.end) + 1
        if line_end <= 0:
            raise ValueError("Japanese Korean fort: missing line ending")
        parent = grant.parent
        indent = _indent(block, parent.start)
        nl = _newline(block)
        lines = [
            "#20261108_kpopmodder: Keep Haeju's original three fort levels under its migrated state and actual control guard.",
            "IF = {", "\tlimit = { 917 = { state_is_fully_controlled_by_ROOT_subject_or_faction_member = yes } }",
            "\t917 = {", "\t\tadd_building_construction = {", "\t\t\ttype = bunker", "\t\t\tlevel = 3",
            "\t\t\tprovince = { id = 1003 }", "\t\t\tinstant_build = yes", "\t\t}", "\t}", "}",
        ]
        insertion = nl + nl.join(indent + line for line in lines)
        return _splice(block, [(line_start, line_end, ""), (parent.end, parent.end, insertion)])
    return _edit_block(text, "JAP_prepare_for_peninsular_warfare", fort)


