#20261203_kpopmodder: Preserve korean_second_wave_geography self checks in the legacy public namespace.
def run_self_checks() -> None:
    """Exercise negative gates, scope copying, formatting and drift rejection."""
    sample = "available = { 328 = { is_owned_by = ROOT is_fully_controlled_by = ROOT } }"
    expanded = _expand_state_scopes(sample, {328: 1})
    if expanded != "available = { 328 = { is_owned_by = ROOT is_fully_controlled_by = ROOT } 941 = { is_owned_by = ROOT is_fully_controlled_by = ROOT } }":
        raise AssertionError("the complete original AND must apply to both policy successors")
    multiline = "\t328 = {\r\n\t\tadd_dynamic_modifier = { modifier = example days = 90 }\r\n\t}"
    clones = _expand_state_scopes(multiline, {328: 1})
    if clones != multiline + "\r\n" + multiline.replace("328 =", "941 =", 1):
        raise AssertionError("multiline effects or CRLF were not preserved")
    for malformed in (expanded, sample.replace("328", "714"), sample + " " + sample):
        try:
            _expand_state_scopes(malformed, {328: 1})
        except ValueError:
            pass
        else:
            raise AssertionError("partial, repeated or drifted input was accepted")
    original_gate = "OR = { " + " ".join(
        f"AND = {{ owns_state = {state} has_full_control_of_state = {state} }}"
        for state in (716, 745, 328, 717, 714, 761, 715, 610)
    ) + " }"
    expanded_gate = _expand_strongholds(original_gate)
    branches = re.findall(r"AND = \{([^{}]*)\}", expanded_gate)
    if len(branches) != 8:
        raise AssertionError("eight source alternatives must remain separate")
    qualifies = lambda owned, controlled: any(
        set(map(int, re.findall(r"\bowns_state = (\d+)", branch))) <= owned
        and set(map(int, re.findall(r"\bhas_full_control_of_state = (\d+)", branch))) <= controlled
        for branch in branches
    )
    if qualifies({941}, {941}) or qualifies({328}, {328}):
        raise AssertionError("a split fragment incorrectly unlocks a complete original stronghold")
    if not qualifies({328, 941}, {328, 941}) or not qualifies({745}, {745}):
        raise AssertionError("complete source regions must still satisfy any-one stronghold")
    if qualifies({328, 941}, {328}) or qualifies({328}, {328, 941}):
        raise AssertionError("lost control of one fragment must block its whole region")
    states = set(POLICY_TARGET_STATES[2])
    if len(states) != 8 or 9803 not in _state_provinces(ROOTS["rt56"] / "history/states/941-Andong.txt"):
        raise AssertionError("regional coverage lost the Guknaeseong center or expanded to all Manchuria")
    union_source = " ".join(f"{state} = {{ is_owned_by = ROOT is_fully_controlled_by = ROOT }}" for state in (328, 714, 717))
    union_expanded = _expand_state_scopes(union_source, {328: 1, 714: 1, 717: 1})
    required = set(map(int, re.findall(r"(\d+) = \{ is_owned_by = ROOT is_fully_controlled_by = ROOT \}", union_expanded)))
    if required != {328, 941, 714, 944, 945, 717, 942, 943}:
        raise AssertionError("M3 target conjunction has a missing or extraneous state")


def _state_provinces(path: Path) -> set[int]:
    text = re.sub(r"#[^\n]*", "", path.read_text(encoding="utf-8-sig"))
    match = re.search(r"\bprovinces\s*=\s*\{([^}]+)\}", text)
    if match is None:
        raise ValueError(f"missing province list: {path}")
    return set(map(int, re.findall(r"\d+", match[1])))


