#20261203_kpopmodder: Preserve upstream_state_references host effects in the legacy public namespace.
def _soviet_effect(data: bytes) -> bytes:
    text, bom = _decode(data)
    node = _block(text, "SOV_start_civil_war")
    entries = [n for n in walk(node.children) if not n.block and n.key in {"attacker", "defender"} and n.value == "918"]
    if len(entries) != 4:
        raise ValueError(f"Soviet civil-war cleanup: expected four Korean endpoints, got {len(entries)}")
    edits = [(n.end - len(n.value), n.end, "1152") for n in entries]
    note = "#20261108_kpopmodder: Keep RT56 civil-war cleanup on the migrated North Hamgyeong border." + _newline(text)
    edits.append((node.start, node.start, note))
    return bom + _splice(text, edits).encode("utf-8")


def _border_constants(data: bytes) -> bytes:
    text, bom = _decode(data)
    node = _block(text, "comintern_starting_border")
    old = [n for n in node.children if n.key == "1028" and not n.op]
    if len(old) != 1:
        raise ValueError("Comintern border: expected the one inherited Korean entry")
    entry = old[0]
    note = "#20261108_kpopmodder: Track the Soviet border in North Hamgyeong after the HOK state split." + _newline(text) + _indent(text, entry.start)
    return bom + _splice(text, [(entry.start, entry.end, note + "1152")]).encode("utf-8")


