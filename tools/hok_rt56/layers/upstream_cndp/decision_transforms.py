#20261203_kpopmodder: Preserve upstream_cndp decision transforms in the legacy public namespace.
def _decisions(base: bytes, donor_root: Path) -> bytes:
    text = base.decode("utf-8")
    if COUNTRY_FLAG in text or any(_blocks(text, key) for key in NEW_IDS):
        raise ValueError("CNDP update already present or unexpected generation flag in base decisions")
    category = _one(text, "KOR_decision_CNDP_category")
    old = text[category.start:category.end]
    current = old
    edits = []
    for key in LEGACY_IDS:
        block = _one(old, key)
        original = old[block.start:block.end]
        visible = _one(original, "visible")
        body = original[visible.opening + 1:visible.closing]
        if [t.value for t in _tokens(body)] != ["has_completed_focus", "=", FOCUS_ID]:
            raise ValueError(f"unreviewed legacy CNDP visibility: {key}")
        at = block.start + visible.start
        line_start = old.rfind("\n", 0, at) + 1
        indent = old[line_start:at]
        if indent.strip():
            raise ValueError(f"legacy CNDP visible block is not on its own line: {key}")
        edits.append((line_start, line_start, indent + _LEGACY_NOTE + _newline(text)))
        insert = block.start + visible.closing
        edits.append((insert, insert, "NOT = { has_country_flag = " + COUNTRY_FLAG + " } "))
    for start, end, replacement in sorted(edits, reverse=True):
        current = current[:start] + replacement + current[end:]
    source = _read(donor_root, DECISIONS).decode("utf-8")
    projects = [_map_geography(_source_project(source, region, state, provinces))
                for region, state, provinces in zip(REGIONS, _STATES, _PROVINCES)]
    nl = _newline(text)
    insertion = nl + (nl + nl).join(_lines_like(project, text) for project in projects) + nl
    current = current[:-1] + insertion + current[-1:]
    return (text[:category.start] + current + text[category.end:]).encode("utf-8")


