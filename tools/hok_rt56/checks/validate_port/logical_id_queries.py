#20261203_kpopmodder: Preserve validate_port logical id queries in the legacy public namespace.
def identified_blocks(
    path: Path, kinds: tuple[str, ...], allowed_depths: set[int]
) -> list[tuple[str, int]]:
    text = read_utf8(path)
    clean = mask_comments(text)
    depths = block_depth_at_line_starts(text)
    pattern = re.compile(
        rf"(?m)^[ \t]*(?:{'|'.join(map(re.escape, kinds))})[ \t]*=[ \t]*\{{"
    )
    found: list[tuple[str, int]] = []
    for match in pattern.finditer(clean):
        start = text.rfind("\n", 0, match.start()) + 1
        if depths.get(start) not in allowed_depths:
            continue
        opening = clean.find("{", match.start(), match.end())
        end = matching_brace(text, opening)
        block = text[opening:end]
        identifier = direct_scalar(block, "id", 1)
        if identifier:
            found.append((identifier, line_number(text, match.start())))
    return found


def direct_block_keys(path: Path, outer: str, target_depth: int) -> list[tuple[str, int]]:
    text = read_utf8(path)
    clean = mask_comments(text)
    outer_match = re.search(rf"(?m)^[ \t]*{re.escape(outer)}[ \t]*=[ \t]*\{{", clean)
    if not outer_match:
        return []
    opening = clean.find("{", outer_match.start(), outer_match.end())
    end = matching_brace(text, opening)
    block = text[opening:end]
    depths = block_depth_at_line_starts(block)
    assignment = re.compile(r"(?m)^[ \t]*([A-Za-z0-9_.:-]+)[ \t]*=[ \t]*\{")
    found: list[tuple[str, int]] = []
    for match in assignment.finditer(mask_comments(block)):
        start = block.rfind("\n", 0, match.start()) + 1
        if depths.get(start) == target_depth:
            absolute = opening + match.start()
            found.append((match.group(1), line_number(text, absolute)))
    return found


def top_level_block_keys(path: Path) -> list[tuple[str, int]]:
    text = read_utf8(path)
    clean = mask_comments(text)
    depths = block_depth_at_line_starts(text)
    assignment = re.compile(r"(?m)^[ \t]*([A-Za-z0-9_.:-]+)[ \t]*=[ \t]*\{")
    found: list[tuple[str, int]] = []
    for match in assignment.finditer(clean):
        start = text.rfind("\n", 0, match.start()) + 1
        if depths.get(start) == 0:
            found.append((match.group(1), line_number(text, match.start())))
    return found


def report_duplicates(
    result: Validation,
    label: str,
    registry: dict[str, list[tuple[str, int]]],
) -> None:
    for identifier, locations in sorted(registry.items()):
        if len(locations) < 2:
            continue
        rendered = ", ".join(f"{path}:{line}" for path, line in locations)
        result.error(f"duplicate {label} ID {identifier!r}: {rendered}")


