#20261203_kpopmodder: Preserve build_east_asia_overrides chinese events in the legacy public namespace.
def build_wtt_prc() -> tuple[str, TextFormat]:
    text, fmt = read_text(RT56_ROOT / "events/WTT_PRC.txt")
    text = expand_command_sequence(
        text,
        "controls_state",
        (525, 527, 917, 918, 919, 920),
        (1144, 1145, 1146),
        2,
        "WTT PRC Korea control lists",
    )
    text = replace_exact(
        text,
        "prioritize = { 525 527 917 918 919 920 }",
        "prioritize = { 525 527 917 918 919 920 1144 1145 1146 }",
        3,
        "WTT PRC Korea priority lists",
    )
    candidates = [
        item
        for item in assignment_blocks(text, "if")
        if "controls_state = 920" in text[item[0] : item[1]]
        and "KOR = { transfer_state = 920 }" in text[item[0] : item[1]]
    ]
    if len(candidates) != 1:
        raise BuildError(f"WTT PRC state-transfer block expected once, found {len(candidates)}")
    start, end = candidates[0]
    block = text[start:end]
    clones = "\n".join(replace_numeric_token(block, 920, state_id) for state_id in (1144, 1145, 1146))
    text = text[:end] + "\n" + clones + text[end:]
    return text, fmt


