#20261203_kpopmodder: Preserve korean_state_split_shared regional scopes in the legacy public namespace.
def _single_region_if(node: Node, text: str, pairs: Mapping[int, int], relative: str) -> int | None:
    if node.key.lower() != "if" or relative not in {"events/WTT_PRC.txt", "events/r56_japan.txt"}:
        return None
    descendants = list(walk(node.children))
    ids = {int(n.key) for n in descendants if n.block and n.key.isdigit() and int(n.key) in pairs}
    ids |= {int(n.value) for n in descendants if not n.block and n.value.isdigit()
            and int(n.value) in pairs and n.key in CONDITIONS | TRANSFERS}
    if len(ids) != 1:
        return None
    # Transfer and owner-notification branches are per state, not all-region gates.
    if relative == "events/WTT_PRC.txt" and any(n.key == "transfer_state" for n in descendants):
        return ids.pop()
    if relative == "events/r56_japan.txt" and any(n.key == "country_event" for n in descendants) and any(n.key == "has_country_flag" and n.value == "sfl_kor_fired" for n in descendants):
        return ids.pop()
    return None


def _fort_scopes(text: str, node: Node, block: str, new: int, newline: str) -> str | None:
    if int(node.key) not in {527, 918} or _condition(node):
        return None
    buildings = [n for n in node.children if n.key == "add_building_construction" and n.block]
    if not buildings:
        return None
    new_provinces = ({912, 6963, 9795, 9918, 11775, 11828, 11835, 11896} if node.key == "527"
                     else {898, 959, 3803, 3860, 6822, 6922, 6944, 11878})
    old_edits: list[tuple[int, int, str]] = []
    moved = []
    for building in buildings:
        province = [n for n in building.children if n.key == "province"]
        if len(province) != 1:
            continue  # Non-province factory reward stays in its retained-ID successor.
        p = province[0]
        if not p.block:
            if p.value.isdigit() and int(p.value) in new_provinces:
                moved.append(text[building.start:building.end])
                old_edits.append((building.start - node.start, building.end - node.start, ""))
            continue
        ids = [n for n in p.children if n.key == "id" and n.value.isdigit()]
        selected = [n for n in ids if int(n.value) in new_provinces]
        if not selected:
            continue
        original = text[building.start:building.end]
        other = [n for n in ids if n not in selected]
        if other:
            new_building = _splice(original, [(n.start-building.start, n.end-building.start, "") for n in other])
            old_building = _splice(original, [(n.start-building.start, n.end-building.start, "") for n in selected])
            old_edits.append((building.start-node.start, building.end-node.start, old_building))
            moved.append(new_building)
        else:
            old_edits.append((building.start-node.start, building.end-node.start, ""))
            moved.append(original)
    if not moved:
        return None
    retained = _splice(block, old_edits)
    indent = _indent(text, node.start)
    added = (f"{new} = {{{newline}" +
             (newline + indent + "\t").join(indent + "\t" + item for item in moved) +
             f"{newline}{indent}}}")
    return retained + newline + indent + added


