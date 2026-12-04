#20261203_kpopmodder: Preserve build_east_asia_overrides startup hooks in the legacy public namespace.
def build_on_actions() -> tuple[str, TextFormat]:
    text, fmt = read_text(RT56_ROOT / "common/on_actions/14_sea_on_actions.txt")
    text = expand_command_sequence(
        text,
        "state",
        (918, 917, 919, 920, 527),
        (1144, 1145, 1146),
        1,
        "SEA resistance state initialization",
    )
    return text, fmt


