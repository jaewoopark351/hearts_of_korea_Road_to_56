#20261203_kpopmodder: Preserve upstream_cndp focus transforms in the legacy public namespace.
def _focuses(base: bytes, donor_root: Path) -> bytes:
    text = base.decode("utf-8")
    target = _focus(text)
    focus = text[target.start:target.end]
    reward = _one(focus, "completion_reward")
    actual = [t.value for t in _tokens(focus[reward.opening + 1:reward.closing])]
    expected = [value for key in LEGACY_IDS for value in ("unlock_decision_tooltip", "=", key)]
    if actual != expected:
        raise ValueError("CNDP base focus no longer contains exactly the seven legacy unlocks")
    source = _read(donor_root, FOCUSES).decode("utf-8")
    source_focus = _focus(source)
    donor = source[source_focus.start:source_focus.end]
    donor_reward = _one(donor, "completion_reward")
    replacement = donor[donor_reward.start:donor_reward.end]
    if _values(replacement, "unlock_decision_tooltip") != list(NEW_IDS) + list(LEGACY_IDS):
        raise ValueError("unreviewed donor CNDP focus unlock branches")
    replacement = _lines_like(replacement, text)
    start, end = target.start + reward.start, target.start + reward.end
    return (text[:start] + replacement + text[end:]).encode("utf-8")


