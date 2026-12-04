#20261203_kpopmodder: Preserve korean_state_split_shared host rebase in the legacy public namespace.
def updated_host_intermediate(relative: str, data: bytes) -> bytes:
    """Apply the pre-split Korean hooks to one exact reviewed 196 host input.

    This is the same nine-state transformation used by the older East-Asia
    producer, with caller-supplied bytes instead of an implicit live-file read.
    The separate host-update layer owns source snapshots and final output pins.
    """
    relative = Path(relative).as_posix()
    if relative not in UPDATED_HOST_SHA256:
        return data
    if hashlib.sha256(data).hexdigest().upper() != UPDATED_HOST_SHA256[relative]:
        raise SplitSharedError(f"updated RT56 shared input drift: {relative}")
    import build_east_asia_overrides as east

    bom = data.startswith(b"\xef\xbb\xbf")
    text = data.decode("utf-8-sig")
    crlf = text.count("\r\n")
    if crlf and re.search(r"(?<!\r)\n", text):
        raise SplitSharedError(f"mixed updated shared input line endings: {relative}")
    fmt = east.TextFormat("\r\n" if crlf else "\n", bom, text.endswith(("\n", "\r")))
    text = text.replace("\r\n", "\n")
    if relative == "common/on_actions/14_sea_on_actions.txt":
        text = east.expand_command_sequence(
            text, "state", (918, 917, 919, 920, 527), (1144, 1145, 1146), 1,
            "updated SEA resistance state initialization",
        )
    else:
        source_ids = (527, 917, 918, 919, 920, 525)
        found = []
        for state_id in source_ids:
            matches = [(start, end, text[start:end])
                       for start, end in east.assignment_blocks(text, str(state_id))
                       if "start_resistance = yes" in text[start:end]
                       and "set_compliance = 15" in text[start:end]
                       and "set_resistance = 1" in text[start:end]]
            if len(matches) != 1:
                raise SplitSharedError(f"updated JAP history resistance block changed: {state_id}")
            found.append(matches[0])
        ordered = sorted(found)
        start, end = ordered[0][0], ordered[-1][1]
        between = text[start:end]
        if any(between.count(f"{state_id} = {{") != 1 for state_id in source_ids):
            raise SplitSharedError("updated JAP history Korean resistance blocks no longer contiguous")
        template = found[0][2]
        body = template[template.find("{") + 1:template.rfind("}")]
        body = re.sub(r"^\n", "", body)
        body = re.sub(r"\n$", "", body)
        lines = ["# HOK starts independent in 1936; initialize RT56-equivalent resistance on annexation.",
                 "1939.3.14 = {"]
        for state_id in east.ALL_KOREA:
            lines.append(f"\t{state_id} = {{")
            lines.extend("\t" + line for line in body.split("\n"))
            lines.append("\t}")
        lines.append("}")
        text = text[:start] + "\n".join(lines) + text[end:]
    parse(text)
    return east.encode_text(text, fmt)


def rebase_updated_host(relative: str, data: bytes, state_id_map: Mapping[int, int]) -> bytes:
    """Compose the reviewed nine-state hook and existing fifteen-state split."""
    relative = Path(relative).as_posix()
    if relative not in UPDATED_HOST_SHA256:
        return data
    return apply_shared(relative, updated_host_intermediate(relative, data), state_id_map)


