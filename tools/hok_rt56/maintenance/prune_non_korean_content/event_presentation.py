#20261203_kpopmodder: Preserve prune_non_korean_content event presentation in the legacy public namespace.
def build_eventpictures_gfx() -> bytes:
    raw = (HOK_ROOT / "interface/eventpictures_HoK.gfx").read_bytes()
    bom = raw.startswith(b"\xef\xbb\xbf")
    text = (raw[3:] if bom else raw).decode("utf-8")
    removals = []
    for start, end in block_spans(text, "spriteType"):
        block = text[start:end]
        if any(f'name = "{name}"' in block for name in REMOVE_EVENT_SPRITES):
            removals.append((start, end))
    if len(removals) != len(REMOVE_EVENT_SPRITES):
        raise PruneError(
            f"expected {len(REMOVE_EVENT_SPRITES)} dead non-Korean news sprites, "
            f"found {len(removals)}"
        )
    for start, end in reversed(removals):
        while end < len(text) and text[end] in " \t\r\n":
            end += 1
        text = text[:start] + text[end:]
    if any(name in text for name in REMOVE_EVENT_SPRITES):
        raise PruneError("dead non-Korean news sprite remains after pruning")
    return (b"\xef\xbb\xbf" if bom else b"") + text.encode("utf-8")


def build_news_events() -> bytes:
    raw = (HOK_ROOT / "events/NewsEvents_KOR.txt").read_bytes()
    bom = raw.startswith(b"\xef\xbb\xbf")
    text = (raw[3:] if bom else raw).decode("utf-8")
    remove_ids = {"newsk.27", "newsj.1", "newsj.2", "newsj.3", "newsj.4"}
    matches: dict[str, tuple[int, int]] = {}
    for start, end in block_spans(text, "news_event"):
        block = text[start:end]
        id_match = re.search(
            r"(?m)^[ \t]*id[ \t]*=[ \t]*([A-Za-z0-9_.-]+)[ \t]*(?:#.*)?\r?$",
            block,
        )
        if id_match and id_match.group(1) in remove_ids:
            identifier = id_match.group(1)
            if identifier in matches:
                raise PruneError(f"duplicate removable event {identifier}")
            matches[identifier] = (start, end)
    missing = remove_ids - set(matches)
    if missing:
        raise PruneError(f"missing events scheduled for removal: {sorted(missing)}")
    for start, end in sorted(matches.values(), reverse=True):
        while end < len(text) and text[end] in " \t\r\n":
            end += 1
        text = text[:start] + text[end:]
    if any(identifier in text for identifier in remove_ids):
        raise PruneError("removed FIN/Japan challenge event still referenced")
    if "fin_finnppong_option_enabled" in text:
        raise PruneError("removed FIN challenge flag still referenced")
    return (b"\xef\xbb\xbf" if bom else b"") + text.encode("utf-8")


