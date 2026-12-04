#20261203_kpopmodder: Preserve korean_second_wave_geography focus geography in the legacy public namespace.
def _expand_state_scopes(text: str, expected: dict[int, int]) -> str:
    """Clone only reviewed state scopes; preserve nested effects and command order."""
    pattern = re.compile(r"(?<![A-Za-z_\d])(328|714|717)([ \t]*=[ \t]*\{)")
    matches = list(pattern.finditer(text))
    counts = {state: sum(int(match[1]) == state for match in matches) for state in expected}
    if counts != expected or any(int(match[1]) not in expected for match in matches):
        raise ValueError(f"unexpected source state scopes: expected {expected}, found {counts}")
    if re.search(r"\b(?:941|942|943|944|945)\s*=\s*\{", text):
        raise ValueError("refusing to re-expand an already adapted regional block")
    for match in reversed(matches):
        end = matching_brace(text, text.index("{", match.start(), match.end()))
        original = text[match.start():end]
        if re.search(pattern, original[match.end() - match.start():]):
            raise ValueError("nested regional state scopes require an explicit merge review")
        newline = "\r\n" if "\r\n" in text else "\n"
        prefix = text[text.rfind("\n", 0, match.start()) + 1:match.start()]
        separator = newline + prefix if "\n" in original else " "
        clones = [str(target) + original[len(match[1]):] for target in STATE_GROUPS[int(match[1])]]
        text = text[:match.start()] + separator.join(clones) + text[end:]
    return text


def _expand_strongholds(text: str) -> str:
    for source, targets in STRONGHOLD_GROUPS.items():
        original = f"AND = {{ owns_state = {source} has_full_control_of_state = {source} }}"
        if text.count(original) != 1:
            raise ValueError(f"expected exactly one original Hwan stronghold {source}")
        replacement = "AND = { " + " ".join(
            f"owns_state = {target} has_full_control_of_state = {target}" for target in targets
        ) + " }"
        text = text.replace(original, replacement, 1)
    return text


def _transform_focus(text: str) -> str:
    for index, group in enumerate(POLICY_FOCUS_GROUPS):
        for position, suffix in enumerate(group):
            identifier = "HOK_KOR_mc_" + suffix
            start, end = identified_block_span(text, "focus", identifier)
            count = 2 if position in (1, 4) else 1
            adapted = _expand_state_scopes(text[start:end], {state: count for state in POLICY_SOURCE_STATES[index]})
            text = text[:start] + adapted + text[end:]
    for identifier in HW_FOCUS_IDS:
        start, end = identified_block_span(text, "focus", identifier)
        text = text[:start] + _expand_strongholds(text[start:end]) + text[end:]
    return text


