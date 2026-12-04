#20261203_kpopmodder: Preserve build_shared_overrides bookmarks in the legacy public namespace.
def find_indented_block(text: str, marker: str) -> tuple[int, int]:
    matches = list(re.finditer(rf"(?m)^[ \t]*{re.escape(marker)}\s*=\s*\{{[^\r\n]*", text))
    if len(matches) != 1:
        raise ValueError(f"expected one indented {marker!r} block, found {len(matches)}")
    match = matches[0]
    opening = text.find("{", match.start(), match.end())
    return match.start(), matching_brace(text, opening) + 1


def build_bookmark() -> bytes:
    host = read_text(RT56_ROOT / "common/bookmarks/the_gathering_storm.txt")
    donor = read_text(HOK_ROOT / "common/bookmarks/the_gathering_storm.txt")
    newline = newline_of(host)
    start, end = find_indented_block(donor, "KOR")
    korean = donor[start:end]
    if 'history = "KOR_GATHERING_STORM_DESC"' not in korean:
        raise ValueError("selected donor bookmark block is not Korea")
    if "label =" not in korean:
        ideology = "\t\t\tideology = democratic\n"
        if korean.count(ideology) != 1:
            raise ValueError("Korean bookmark ideology anchor changed")
        korean = korean.replace(
            ideology,
            ideology + "\t\t\tlabel = { country_asia new_r56_content }\n",
            1,
        )
    korean = normalize_newlines(korean, newline)

    if re.search(r'(?m)^\s*KOR\s*=\s*\{', host):
        raise ValueError("RT56 bookmark now contains Korea; review merge manually")
    anchor = f"\t\tCAN = {{{newline}"
    if host.count(anchor) != 1:
        raise ValueError("RT56 bookmark CAN insertion anchor changed")
    return host.replace(anchor, korean + newline * 2 + anchor, 1).encode("utf-8")


