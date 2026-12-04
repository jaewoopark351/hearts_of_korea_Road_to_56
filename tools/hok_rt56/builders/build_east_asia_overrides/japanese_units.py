#20261203_kpopmodder: Preserve build_east_asia_overrides japanese units in the legacy public namespace.
def build_jap_land_oob(filename: str) -> tuple[str, TextFormat]:
    text, fmt = read_text(VANILLA_ROOT / "history/units" / filename)
    replacements = (
        (
            "\t\tlocation = 4052 #Pyongyang",
            "\t\tlocation = 7169 #Sendai; HoK keeps Korea independent in 1936",
        ),
        (
            "\t\tlocation = 7125 #Seoul",
            "\t\tlocation = 12031 #Kobe; HoK keeps Korea independent in 1936",
        ),
        (
            "\t\tlocation = 4056 #Pusan",
            "\t\tlocation = 10011 #Tsushima; HoK keeps Korea independent in 1936",
        ),
    )
    for old, new in replacements:
        text = replace_exact(text, old, new, 1, f"{filename} independent-Korea OOB")
    return text, fmt


def build_jap_1936_oob() -> tuple[str, TextFormat]:
    return build_jap_land_oob("JAP_1936.txt")


def build_jap_1936_nsb_oob() -> tuple[str, TextFormat]:
    return build_jap_land_oob("JAP_1936_nsb.txt")


def build_jap_1936_naval_legacy_oob() -> tuple[str, TextFormat]:
    text, fmt = read_text(
        VANILLA_ROOT / "history/units/JAP_1936_naval_legacy.txt"
    )
    text = replace_exact(
        text,
        "\t\t\tlocation = 4056  # Pusan",
        "\t\t\tlocation = 10011  # Tsushima; HoK keeps Korea independent in 1936",
        1,
        "JAP_1936_naval_legacy independent-Korea OOB",
    )
    return text, fmt


