#20261203_kpopmodder: Preserve build_east_asia_overrides japanese decisions in the legacy public namespace.
def build_jap_decisions() -> tuple[str, TextFormat]:
    text, fmt = read_text(RT56_ROOT / "common/decisions/JAP.txt")
    text = replace_state_assignments(
        text,
        {1029: (1144,), 1030: (920,), 1031: (1145, 919, 1146)},
        3,
        "JAP Korean surrender state lists",
    )
    text = clone_filtered_blocks(
        text,
        "918",
        lambda block: "is_controlled_by_ROOT_or_ally = no" in block,
        (917,),
        3,
        "JAP Korean surrender Hwanghae states",
    )
    old = "\t\t\thas_full_control_of_state = 525\n\t\t\thas_full_control_of_state = 527"
    new = "\n".join(f"\t\t\thas_full_control_of_state = {state_id}" for state_id in ALL_KOREA)
    text = replace_exact(text, old, new, 1, "JAP release-Korea full-control requirement")
    return text, fmt


def build_hok_jap_decisions() -> tuple[str, TextFormat]:
    donor, _ = read_text(HOK_ROOT / "common/decisions/JAP.txt")
    start, end = named_block(donor, "JAP_war_on_korea_category")
    block = donor[start:end]
    text = (
        "# HOK-only Japan warning/ultimatum chain, extracted from the historical donor.\n"
        "# The shared JAP decision database is rebased separately from current RT56.\n\n"
        + block
        + "\n"
    )
    return text, TextFormat("\r\n", False, True)


