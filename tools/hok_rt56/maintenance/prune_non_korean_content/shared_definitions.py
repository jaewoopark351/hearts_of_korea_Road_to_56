#20261203_kpopmodder: Preserve prune_non_korean_content shared definitions in the legacy public namespace.
def build_game_rules() -> bytes:
    raw = (HOK_ROOT / "common/game_rules/hok_game_rules.txt").read_bytes()
    bom = raw.startswith(b"\xef\xbb\xbf")
    text = (raw[3:] if bom else raw).decode("utf-8")
    for key in REMOVE_RULES:
        text = remove_named_block(text, key)
    if any(key in text for key in REMOVE_RULES):
        raise PruneError("non-Korean rule key remains after pruning")
    return (b"\xef\xbb\xbf" if bom else b"") + text.encode("utf-8")


def build_country_leader_traits() -> bytes:
    raw = (HOK_ROOT / "common/country_leader/00_hok_traits.txt").read_bytes()
    bom = raw.startswith(b"\xef\xbb\xbf")
    text = (raw[3:] if bom else raw).decode("utf-8")
    for key in REMOVE_NON_KOREAN_TRAITS:
        text = remove_named_block(text, key)
    if any(key in text for key in REMOVE_NON_KOREAN_TRAITS):
        raise PruneError("orphan Japan trait remains after pruning")
    return (b"\xef\xbb\xbf" if bom else b"") + text.encode("utf-8")


def build_decision_gfx() -> bytes:
    raw = (HOK_ROOT / "interface/decisions_HoK.gfx").read_bytes()
    bom = raw.startswith(b"\xef\xbb\xbf")
    text = (raw[3:] if bom else raw).decode("utf-8")
    removals = []
    for start, end in block_spans(text, "spriteType"):
        block = text[start:end]
        if any(f'name = "{name}"' in block for name in REMOVE_SPRITES):
            removals.append((start, end))
    if len(removals) != len(REMOVE_SPRITES):
        raise PruneError(f"expected {len(REMOVE_SPRITES)} unused decision sprites, found {len(removals)}")
    for start, end in reversed(removals):
        while end < len(text) and text[end] in " \t\r\n":
            end += 1
        text = text[:start] + text[end:]
    if any(name in text for name in REMOVE_SPRITES):
        raise PruneError("unused decision sprite name remains after pruning")
    return (b"\xef\xbb\xbf" if bom else b"") + text.encode("utf-8")


def build_gfx_without_named_sprites(
    relative: str, block_key: str, names: tuple[str, ...]
) -> bytes:
    raw = (HOK_ROOT / relative).read_bytes()
    bom = raw.startswith(b"\xef\xbb\xbf")
    text = (raw[3:] if bom else raw).decode("utf-8")
    wanted = set(names)
    found: set[str] = set()
    removals: list[tuple[int, int]] = []
    for start, end in block_spans(text, block_key):
        block = text[start:end]
        match = re.search(r'(?m)^[ \t]*name[ \t]*=[ \t]*"([^"]+)"', block)
        if not match or match.group(1) not in wanted:
            continue
        name = match.group(1)
        if name in found:
            raise PruneError(f"duplicate removable sprite {name} in {relative}")
        found.add(name)
        removals.append((start, end))
    if found != wanted:
        raise PruneError(f"missing removable sprites in {relative}: {sorted(wanted - found)}")
    for start, end in reversed(removals):
        while end < len(text) and text[end] in " \t\r\n":
            end += 1
        text = text[:start] + text[end:]
    if any(name in text for name in wanted):
        raise PruneError(f"removed sprite token remains in {relative}")
    return (b"\xef\xbb\xbf" if bom else b"") + text.encode("utf-8")


