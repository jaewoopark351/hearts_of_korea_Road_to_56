#20261203_kpopmodder: Preserve prune_non_korean_content music registry in the legacy public namespace.
def build_music_asset() -> bytes:
    relative = "music/hok_music.asset"
    raw = (HOK_ROOT / relative).read_bytes()
    bom = raw.startswith(b"\xef\xbb\xbf")
    text = (raw[3:] if bom else raw).decode("utf-8")
    matches: list[tuple[int, int]] = []
    for start, end in block_spans(text, "music"):
        block = text[start:end]
        if re.search(r'(?m)^[ \t]*name[ \t]*=[ \t]*"Minshu_ikki"', block):
            matches.append((start, end))
    if len(matches) != 1:
        raise PruneError(f"expected one Minshu_ikki music block, found {len(matches)}")
    start, end = matches[0]
    while end < len(text) and text[end] in " \t\r\n":
        end += 1
    text = text[:start] + text[end:]
    if "Minshu_ikki" in text:
        raise PruneError("Minshu_ikki remains in generated music asset")
    return (b"\xef\xbb\xbf" if bom else b"") + text.encode("utf-8")


