#20261203_kpopmodder: Preserve migrate_hok_ids event repairs in the legacy public namespace.
def repair_korea_events(data: bytes) -> bytes:
    bom = data.startswith(b"\xef\xbb\xbf")
    text = (data[3:] if bom else data).decode("utf-8")
    event_start = re.compile(r"(?m)^[ \t]*country_event[ \t]*=[ \t]*\{")

    def find_event_span(identifier: str) -> tuple[int, int] | None:
        for event_match in event_start.finditer(text):
            event_opening = text.find("{", event_match.start(), event_match.end())
            event_end = matching_brace(text, event_opening)
            event_block = text[event_match.start():event_end]
            event_id = re.search(
                r"(?m)^[ \t]*id[ \t]*=[ \t]*(kor_events\.[0-9]+)[ \t]*\r?$",
                event_block,
            )
            if event_id and event_id.group(1) == identifier:
                return event_match.start(), event_end
        return None

    identified: dict[str, tuple[int, int]] = {}
    for match in event_start.finditer(text):
        opening = text.find("{", match.start(), match.end())
        end = matching_brace(text, opening)
        block = text[match.start():end]
        id_match = re.search(
            r"(?m)^[ \t]*id[ \t]*=[ \t]*(kor_events\.[0-9]+)[ \t]*\r?$",
            block,
        )
        if id_match:
            identified[id_match.group(1)] = (match.start(), end)

    required = {"kor_events.51", "kor_events.55"}
    if required - set(identified):
        raise ValueError(
            f"missing reviewed Korea event blocks: {sorted(required - set(identified))}"
        )

    if "kor_events.44" in identified:
        start, end = identified["kor_events.44"]
        while end < len(text) and text[end] in " \t\r\n":
            end += 1
        text = text[:start] + text[end:]

    for identifier, picture in (
        ("kor_events.51", "GFX_report_event_usa_destroyers"),
        ("kor_events.55", "GFX_report_event_merchant_ship_01"),
    ):
        # Re-find after the preceding deletion changed offsets.
        span = find_event_span(identifier)
        if span is None:
            raise ValueError(f"cannot re-find event {identifier}")
        block_start, block_end = span
        block = text[block_start:block_end]
        placeholder = re.compile(
            r"(?m)^([ \t]*picture[ \t]*=[ \t]*)GFX_[ \t]*\r?$"
        )
        resolved = re.compile(
            rf"(?m)^[ \t]*picture[ \t]*=[ \t]*{re.escape(picture)}[ \t]*\r?$"
        )
        placeholder_count = len(placeholder.findall(block))
        resolved_count = len(resolved.findall(block))
        if placeholder_count == 0 and resolved_count == 1:
            continue
        if placeholder_count != 1 or resolved_count:
            raise ValueError(f"unexpected picture placeholder count in {identifier}")
        placeholder_match = placeholder.search(block)
        if placeholder_match is None:
            raise ValueError(f"cannot locate picture placeholder in {identifier}")
        replacement = placeholder_match.group(0).replace("GFX_", picture, 1)
        block = (
            block[:placeholder_match.start()]
            + replacement
            + block[placeholder_match.end():]
        )
        text = text[:block_start] + block + text[block_end:]

    if "picture = GFX_\r" in text or "picture = GFX_\n" in text:
        raise ValueError("empty event picture placeholder remains")
    payload = text.encode("utf-8")
    return (b"\xef\xbb\xbf" if bom else b"") + payload


#20261107_kpopmodder: Keep the legacy migration comparison below exact civic, naval, feature and state-split reversals.
