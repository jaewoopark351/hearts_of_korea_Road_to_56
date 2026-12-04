#20261203_kpopmodder: Preserve check_review_followup effect equivalence in the legacy public namespace.
def _check_effects(before: bytes, after: bytes) -> None:
    newline = _newline(before)
    _require(_newline(after) == newline, "legacy effect line endings changed")
    note = EFFECT_NOTE.encode("utf-8")
    note_line = b"\t\t" + note + newline
    _require(note not in before and after.count(note) == 2 and after.count(note_line) == 2,
             "legacy display repair must add exactly two prescribed helper notes")
    old_tokens, new_tokens = _tokens(before), _tokens(after)
    old_helpers, new_helpers = _helpers(old_tokens), _helpers(new_tokens)
    removals = []
    counts: Counter[str] = Counter()
    for helper, expected in _CHANGES.items():
        old_commands = _helper_commands(old_tokens, old_helpers[helper])
        new_commands = _helper_commands(new_tokens, new_helpers[helper])
        _require(len(old_commands) == len(new_commands) == 3,
                 f"legacy helper must keep its three effects: {helper}")
        helper_start, helper_stop = new_helpers[helper]
        helper_bytes = after[new_tokens[helper_start - 1][1]:new_tokens[helper_stop][2]]
        _require(helper_bytes.count(note_line) == 1
                 and note_line + b"\t\tadd_to_variable" in helper_bytes,
                 f"legacy helper note is outside its first variable effect: {helper}")
        for (old_start, old_stop), (new_start, new_stop), (variable, value, tooltip) in zip(
            old_commands, new_commands, expected
        ):
            _require([token[0] for token in old_tokens[old_start:old_stop]] == [variable, "=", value],
                     f"unreviewed legacy ancestor effect: {helper}/{variable}")
            _require([token[0] for token in new_tokens[new_start:new_stop]]
                     == [variable, "=", value, "tooltip", "=", tooltip],
                     f"legacy effect value, order or metadata changed: {helper}/{variable}")
            left = new_tokens[new_start + 2][2]
            right = new_tokens[new_start + 5][2]
            _require(after[left:right] == b" tooltip = " + tooltip.encode("utf-8"),
                     f"unreviewed tooltip metadata bytes: {helper}/{variable}")
            removals.append((left, right))
            counts[tooltip] += 1
    _require(counts == Counter({CHANGE_KEY: 2, "HOK_KOR_civic_influence_change_tt": 1,
                               "HOK_KOR_procurement_corruption_change_tt": 2,
                               "HOK_KOR_institutional_capture_change_tt": 1}),
             "legacy display metadata inventory changed")
    restored = after
    for start, stop in sorted(removals, reverse=True):
        restored = restored[:start] + restored[stop:]
    restored = restored.replace(note_line, b"")
    _require(restored == before, "legacy display repair changed bytes beyond six metadata fields and two notes")
    _require([token[0] for token in _tokens(restored)] == [token[0] for token in old_tokens],
             "legacy display repair changed ordered script tokens or quoted strings")


