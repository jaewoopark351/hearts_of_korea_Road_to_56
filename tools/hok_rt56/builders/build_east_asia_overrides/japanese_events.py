#20261203_kpopmodder: Preserve build_east_asia_overrides japanese events in the legacy public namespace.
def build_wtt_japan() -> tuple[str, TextFormat]:
    text, fmt = read_text(RT56_ROOT / "events/WTT_Japan.txt")
    text = replace_exact(
        text,
        "\t\t\t\t\t\tcontrols_state = 921",
        "\t\t\t\t\t\tcontrols_state = 920",
        1,
        "RT56 WTT Japan Gyeongsang typo",
    )
    text = expand_command_sequence(text, "controls_state", (525, 527, 917, 918, 919, 920), (1144, 1145, 1146), 4, "WTT Japan control sets")
    text = expand_command_sequence(text, "transfer_state", (525, 527, 917, 918, 919, 920), (1144, 1145, 1146), 5, "WTT Japan transfer sets")
    text = expand_command_sequence(text, "state", (525, 527, 917, 918, 919, 920), (1144, 1145, 1146), 1, "WTT Japan exclusion set")
    text = expand_command_sequence(
        text,
        "transfer_state",
        (528,),
        (1147,),
        2,
        "WTT Japan Japanese-mainland Tsushima transfers",
    )
    return text, fmt


def build_sea_japan() -> tuple[str, TextFormat]:
    text, fmt = read_text(RT56_ROOT / "events/SEA_Japan.txt")
    pattern = re.compile(r"(?m)^(?P<indent>[ \t]*)state[ \t]*=[ \t]*917[^\n]*$")
    matches = list(pattern.finditer(text))
    if len(matches) != 1:
        raise BuildError(
            f"SEA Japan Korean civil-war south filter: expected state 917 once, found {len(matches)}"
        )
    text = pattern.sub(
        lambda match: match.group(0)
        + "".join(
            f"\n{match.group('indent')}state = {state_id} # HOK-RT56 Korean split"
            for state_id in (1144, 1145, 1146)
        ),
        text,
    )
    return text, fmt


def build_election_events() -> tuple[str, TextFormat]:
    text, fmt = read_text(RT56_ROOT / "events/ElectionEvents.txt")
    event_ids = tuple(range(2, 9)) + tuple(range(11, 18))
    exclusion = (
        "\n\t\t# HOK owns Korea's post-focus election flow.\n"
        "\t\tNOT = {\n"
        "\t\t\tAND = {\n"
        "\t\t\t\ttag = KOR\n"
        "\t\t\t\thas_completed_focus = KOR_democracy_advance_forward\n"
        "\t\t\t}\n"
        "\t\t}"
    )
    for event_id in event_ids:
        start, end = identified_block(text, "country_event", f"election.{event_id}")
        event = text[start:end]
        triggers = [
            item
            for item in assignment_blocks(event, "trigger")
            if event[item[0] : item[1]].startswith("\ttrigger")
        ]
        if len(triggers) != 1:
            raise BuildError(
                f"election.{event_id}: expected one event-level trigger, found {len(triggers)}"
            )
        trigger_start, trigger_end = triggers[0]
        trigger = event[trigger_start:trigger_end]
        if "KOR_democracy_advance_forward" in trigger:
            raise BuildError(f"election.{event_id} already contains HOK exclusion")
        opening = trigger.find("{")
        trigger = trigger[: opening + 1] + exclusion + trigger[opening + 1 :]
        event = event[:trigger_start] + trigger + event[trigger_end:]
        text = text[:start] + event + text[end:]
    if text.count("KOR_democracy_advance_forward") != len(event_ids):
        raise BuildError("election exclusion count mismatch")
    return text, fmt


