#20261203_kpopmodder: Preserve build_east_asia_overrides japanese history in the legacy public namespace.
def build_jap_history() -> tuple[str, TextFormat]:
    text, fmt = read_text(RT56_ROOT / "history/countries/JAP - Japan.txt")
    source_ids = (527, 917, 918, 919, 920, 525)
    found: list[tuple[int, int, str]] = []
    for state_id in source_ids:
        candidates = [
            (start, end, text[start:end])
            for start, end in assignment_blocks(text, str(state_id))
            if "start_resistance = yes" in text[start:end]
            and "set_compliance = 15" in text[start:end]
            and "set_resistance = 1" in text[start:end]
        ]
        if len(candidates) != 1:
            raise BuildError(f"JAP history state {state_id} resistance block expected once, found {len(candidates)}")
        found.append(candidates[0])
    ordered = sorted(found)
    start = ordered[0][0]
    end = ordered[-1][1]
    between = text[start:end]
    for state_id in source_ids:
        if between.count(f"{state_id} = {{") != 1:
            raise BuildError("JAP history Korean resistance blocks are no longer contiguous")
    template = found[0][2]
    template_body_start = template.find("{") + 1
    template_body_end = template.rfind("}")
    body = template[template_body_start:template_body_end]
    body = re.sub(r"^\n", "", body)
    body = re.sub(r"\n$", "", body)
    body_lines = body.split("\n")
    date_lines = [
        "# HOK starts independent in 1936; initialize RT56-equivalent resistance on annexation.",
        "1939.3.14 = {",
    ]
    for state_id in ALL_KOREA:
        date_lines.append(f"\t{state_id} = {{")
        date_lines.extend("\t" + line for line in body_lines)
        date_lines.append("\t}")
    date_lines.append("}")
    text = text[:start] + "\n".join(date_lines) + text[end:]
    return text, fmt


