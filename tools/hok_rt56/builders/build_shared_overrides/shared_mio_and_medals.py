#20261203_kpopmodder: Preserve build_shared_overrides shared mio and medals in the legacy public namespace.
def validate_rt56_difficulty_ownership() -> None:
    required = (
        'key = "custom_diff_strong_kor"',
        "modifier = diff_strong_ai_generic",
        "countries = { KOR }",
        "multiplier = 2.0",
    )
    for source in (
        HOK_ROOT / "common/difficulty_settings/00_difficulty.txt",
        RT56_ROOT / "common/difficulty_settings/00_difficulty.txt",
    ):
        text = read_text(source)
        matches = []
        for start, end in block_spans(text, "difficulty_setting", top_level=False):
            block = text[start:end]
            if 'key = "custom_diff_strong_kor"' in block:
                matches.append(block)
        if len(matches) != 1 or any(token not in matches[0] for token in required):
            raise ValueError(f"unexpected Korean difficulty definition in {source}")


def build_generic_mio() -> bytes:
    host_path = RT56_ROOT / "common/military_industrial_organization/organizations/00_generic_organization.txt"
    text = read_text(host_path)
    newline = newline_of(text)
    start, end = block_spans(text, "generic_tank_organization", top_level=True)[0]
    block = text[start:end]
    if "tag = KOR" in block:
        raise ValueError("RT56 generic tank MIO already mentions KOR; review merge manually")
    anchor = f"\tallowed = {{{newline}"
    if block.count(anchor) != 1:
        raise ValueError("generic tank MIO allowed-block anchor changed")
    addition = f"\t\tNOT = {{ tag = KOR }} # HOK provides dedicated tank MIOs{newline}"
    merged = block.replace(anchor, anchor + addition, 1)
    return (text[:start] + merged + text[end:]).encode("utf-8")


def build_medal_triggers() -> bytes:
    host = read_text(RT56_ROOT / "common/scripted_triggers/unit_medals_scripted_triggers.txt")
    donor = read_text(HOK_ROOT / "common/scripted_triggers/unit_medals_scripted_triggers.txt")
    newline = newline_of(host)
    korean = normalize_newlines(one_block(donor, "should_have_korean_medals_trigger"), newline)

    any_spans = block_spans(host, "should_have_any_unique_medals_trigger", top_level=True)
    if len(any_spans) != 1 or "should_have_korean_medals_trigger" in host:
        raise ValueError("RT56 medal trigger structure changed")
    start, end = any_spans[0]
    aggregate = host[start:end]
    suffix = f"\t}}{newline}}}"
    if not aggregate.endswith(suffix):
        raise ValueError("unique-medal aggregate closing structure changed")
    aggregate = aggregate[: -len(suffix)] + (
        f"\t\tshould_have_korean_medals_trigger = yes{newline}" + suffix
    )
    return (
        host[:start]
        + korean
        + newline * 2
        + aggregate
        + host[end:]
    ).encode("utf-8")


