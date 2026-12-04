#20261203_kpopmodder: Preserve build_east_asia_overrides foreign peace ai in the legacy public namespace.
def build_sov_peace_ai() -> tuple[str, TextFormat]:
    text, fmt = read_text(
        VANILLA_ROOT / "common/peace_conference/ai_peace/SOV.txt"
    )
    text = replace_exact(
        text,
        "                state = 527\n                state = 1028",
        "                state = 527\n"
        "                state = 918\n"
        "\t\t\t\tstate = 917 # HoK: Hwanghae",
        1,
        "SOV northern Korea peace AI",
    )
    text = replace_exact(
        text,
        "                state = 525\n"
        "                state = 1029\n"
        "                state = 1031\n"
        "                state = 1030",
        "                state = 525\n"
        "                state = 1144\n"
        "                state = 1145\n"
        "                state = 920\n"
        "\t\t\t\tstate = 919 # HoK: Jeolla\n"
        "\t\t\t\tstate = 1146 # HoK: Jeju",
        1,
        "SOV southern Korea peace AI",
    )
    return text, fmt


def build_usa_peace_ai() -> tuple[str, TextFormat]:
    text, fmt = read_text(
        VANILLA_ROOT / "common/peace_conference/ai_peace/USA.txt"
    )
    text = replace_exact(
        text,
        "                    state = 525\n"
        "                    state = 1029\n"
        "                    state = 1031\n"
        "                    state = 1030",
        "                    state = 525\n"
        "                    state = 1144\n"
        "                    state = 1145\n"
        "                    state = 920\n"
        "\t\t\t\t\tstate = 919 # HoK: Jeolla\n"
        "\t\t\t\t\tstate = 1146 # HoK: Jeju",
        2,
        "USA southern Korea peace AI",
    )
    text = replace_exact(
        text,
        "                    state = 527\n                    state = 1028",
        "                    state = 527\n"
        "                    state = 918\n"
        "\t\t\t\t\tstate = 917 # HoK: Hwanghae",
        1,
        "USA northern Korea peace AI",
    )
    return text, fmt


