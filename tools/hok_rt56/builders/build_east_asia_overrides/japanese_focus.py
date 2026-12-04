#20261203_kpopmodder: Preserve build_east_asia_overrides japanese focus in the legacy public namespace.
def build_r56_japan() -> tuple[str, TextFormat]:
    text, fmt = read_text(RT56_ROOT / "events/r56_japan.txt")
    text = clone_filtered_blocks(
        text,
        "920",
        lambda block: "tag = JAP" in block and "is_puppet_of = JAP" in block,
        (1144, 1145, 1146),
        1,
        "r56 Japan loss-state trigger scopes",
    )
    pair = (
        "\t\t\t920 = { is_controlled_by = JAP }\n"
        "\t\t\t920 = { controller = { is_puppet_of = JAP } } "
    )
    extra_pairs = "\n".join(
        f"\t\t\t{state_id} = {{ is_controlled_by = JAP }}\n"
        f"\t\t\t{state_id} = {{ controller = {{ is_puppet_of = JAP }} }} "
        for state_id in (1144, 1145, 1146)
    )
    text = replace_exact(text, pair, pair + "\n" + extra_pairs, 1, "r56 Japan loss-state trigger pairs")

    candidates = [
        item
        for item in assignment_blocks(text, "if")
        if text[item[0] : item[1]].count("920 = {") == 2
        and "sfl_kor_fired" in text[item[0] : item[1]]
    ]
    if len(candidates) != 1:
        raise BuildError(f"r56 Japan controller-dispatch block expected once, found {len(candidates)}")
    start, end = candidates[0]
    block = text[start:end]
    clones = "\n".join(replace_numeric_token(block, 920, state_id) for state_id in (1144, 1145, 1146))
    text = text[:end] + "\n" + clones + text[end:]

    text = clone_filtered_blocks(
        text,
        "920",
        lambda block: "is_controlled_by = ROOT" in block and "is_owned_by = ROOT" not in block,
        (1144, 1145, 1146),
        2,
        "r56 Japan controlled south-state scopes",
    )
    text = clone_filtered_blocks(
        text,
        "920",
        lambda block: "is_owned_by = ROOT" in block and "is_controlled_by = ROOT" not in block,
        (1144, 1145, 1146),
        1,
        "r56 Japan owned south-state scopes",
    )
    text = clone_filtered_blocks(
        text,
        "920",
        lambda block: "is_owned_by = ROOT" in block and "is_controlled_by = ROOT" in block,
        (1144, 1145, 1146),
        1,
        "r56 Japan owned-and-controlled south-state scopes",
    )
    text = expand_command_sequence(
        text,
        "transfer_state",
        (525, 919, 920),
        (1144, 1145, 1146),
        3,
        "r56 Japan south-state transfers",
    )
    text = expand_command_sequence(
        text,
        "set_state_controller",
        (525, 920, 919),
        (1144, 1145, 1146),
        1,
        "r56 Japan occupation-zone controllers",
    )
    return text, fmt


