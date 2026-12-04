#20261203_kpopmodder: Preserve korean_state_split_shared shared transform in the legacy public namespace.
def apply_shared(relative: str, data: bytes, state_id_map: Mapping[int, int], *,
                 expected_before_sha256: str | None = None) -> bytes:
    """Transform one reviewed host-based input; reject drift and repeat application."""
    relative = Path(relative).as_posix()
    if relative not in SHARED_PATHS:
        return data
    if expected_before_sha256 is not None and hashlib.sha256(data).hexdigest().upper() != expected_before_sha256.upper():
        raise SplitSharedError(f"shared split input hash mismatch: {relative}")
    bom = data.startswith(b"\xef\xbb\xbf")
    text = data.decode("utf-8-sig")
    if HEADER in text:
        raise SplitSharedError(f"shared split already applied: {relative}")
    newline = "\r\n" if "\r\n" in text else "\n"
    pairs, north, south = _groups(state_id_map)
    if relative == "events/SEA_Japan.txt":
        result = _sea_groups(text, north, south, newline)
    elif relative == "common/scripted_triggers/JAP_scripted_triggers.txt":
        result = _trigger_groups(text, north, south, newline)
    else:
        if relative == "common/decisions/JAP.txt":
            text = _move_jap_border(text, pairs[918])
        nodes = parse(text)

        def render(node: Node) -> str:
            raw = text[node.start:node.end]
            region = _single_region_if(node, text, pairs, relative)
            if region is not None:
                return raw + newline + _indent(text, node.start) + _rename_region(raw, region, pairs[region])
            if not node.block:
                if node.op != "=" or not node.value.isdigit() or int(node.value) not in pairs:
                    return raw
                old = int(node.value)
                new = pairs[old]
                # Both Chinese controller-identity proxies deliberately retain state 527.
                if relative == "common/national_focus/china_shared_TSR.txt" and node.key == "controls_state" and old == 527 and any(a.key == "525" for a in _ancestors(node)):
                    return raw
                if node.key == "state":
                    return f"OR = {{ {raw} {node.key} = {new} }}"
                if node.key in CONDITIONS:
                    return f"AND = {{ {raw} {node.key} = {new} }}"
                if node.key in TRANSFERS:
                    return raw + newline + _indent(text, node.start) + f"{node.key} = {new}"
                return raw
            if node.key in {"generator", "states", "prioritize"} and node.children and all(not n.op and n.key.isdigit() for n in node.children):
                values = [int(n.key) for n in node.children]
                if node.key == "prioritize" and len(values) == 1:
                    return raw  # Explicit single preferred facility site remains single.
                edits = [(n.start-node.start, n.end-node.start, f"{n.key} {pairs[int(n.key)]}")
                         for n in node.children if int(n.key) in pairs]
                return _splice(raw, edits)
            if node.key.isdigit() and int(node.key) in pairs:
                old = int(node.key)
                if relative == "common/national_focus/japan.txt":
                    forts = _fort_scopes(text, node, raw, pairs[old], newline)
                    if forts is not None:
                        return forts
                # Capacity and single-location industrial rewards stay at the retained site.
                if any(c.key == "free_building_slots" for c in node.children):
                    return raw
                rendered = _splice(raw, [(c.start-node.start, c.end-node.start, render(c)) for c in node.children])
                if _condition(node):
                    indent = _indent(text, node.start)
                    return (f"AND = {{{newline}{indent}\t{rendered}{newline}{indent}\t" +
                            _scope_clone(rendered, old, pairs[old]) + f"{newline}{indent}}}")
                safe_effects = {"start_resistance", "set_compliance", "set_resistance", "set_garrison_strength",
                                "set_demilitarized_zone", "add_core_of", "remove_core_of", "set_state_flag", "clr_state_flag"}
                if node.children and all(c.key in safe_effects for c in node.children):
                    return rendered + newline + _indent(text, node.start) + _scope_clone(rendered, old, pairs[old])
                return rendered
            return _splice(raw, [(c.start-node.start, c.end-node.start, render(c)) for c in node.children])

        result = _splice(text, [(n.start, n.end, render(n)) for n in nodes])
    if result == text:
        raise SplitSharedError(f"shared split made no reviewed change: {relative}")
    parse(result)
    return (b"\xef\xbb\xbf" if bom else b"") + (HEADER + newline + result).encode("utf-8")


