#20261203_kpopmodder: Preserve build_east_asia_overrides japanese triggers in the legacy public namespace.
def build_jap_scripted_triggers() -> tuple[str, TextFormat]:
    text, fmt = read_text(VANILLA_ROOT / "common/scripted_triggers/JAP_scripted_triggers.txt")
    home_start, home_end = named_block(text, "JAP_is_home_islands_state")
    home = text[home_start:home_end]
    home = replace_exact(
        home,
        "\t\t\tstate = 526 # Okinawa",
        "\t\t\tstate = 526 # Okinawa\n\t\t\tstate = 1147 # HOK-RT56: Tsushima split from state 528",
        1,
        "JAP home-islands Tsushima hook",
    )
    text = text[:home_start] + home + text[home_end:]
    korean = """is_korean_state = {
\tOR = {
""" + "".join(f"\t\tstate = {state_id}\n" for state_id in ALL_KOREA) + "\t}\n}"
    south = """is_south_korean_state = {
\tOR = {
""" + "".join(f"\t\tstate = {state_id}\n" for state_id in SOUTH_KOREA) + "\t}\n}"
    north = """is_north_korean_state = {
\tOR = {
""" + "".join(f"\t\tstate = {state_id}\n" for state_id in NORTH_KOREA) + "\t}\n}"
    text = replace_named_block(text, "is_korean_state", korean)
    text = replace_named_block(text, "is_south_korean_state", south)
    text = replace_named_block(text, "is_north_korean_state", north)
    return text, fmt


