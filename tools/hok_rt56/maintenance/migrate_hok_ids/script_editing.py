#20261203_kpopmodder: Preserve migrate_hok_ids script editing in the legacy public namespace.
def canonical_text_bytes(data: bytes) -> bytes:
    """Ignore only newline convention and a final newline during comparison."""
    return data.replace(b"\r\n", b"\n").rstrip(b"\n")


def matching_brace(text: str, opening: int) -> int:
    depth = 0
    quoted = False
    escaped = False
    comment = False
    for index in range(opening, len(text)):
        char = text[index]
        if char in "\r\n":
            comment = False
            continue
        if comment:
            continue
        if quoted:
            if escaped:
                escaped = False
            elif char == "\\":
                escaped = True
            elif char == '"':
                quoted = False
            continue
        if char == "#":
            comment = True
        elif char == '"':
            quoted = True
        elif char == "{":
            depth += 1
        elif char == "}":
            depth -= 1
            if depth == 0:
                return index + 1
    raise ValueError(f"unclosed event block at offset {opening}")


def stripped_line(line: str) -> str:
    return line.rstrip("\r\n").strip()


def replace_unique_line(
    block: str, old: str, new: str, label: str
) -> str:
    lines = block.splitlines(keepends=True)
    old_indexes = [index for index, line in enumerate(lines) if stripped_line(line) == old]
    new_indexes = [index for index, line in enumerate(lines) if stripped_line(line) == new]
    if not old_indexes and len(new_indexes) == 1:
        return block
    if len(old_indexes) != 1 or new_indexes:
        raise ValueError(
            f"{label}: expected one old line and no new line; "
            f"old={len(old_indexes)} new={len(new_indexes)}"
        )
    index = old_indexes[0]
    line = lines[index]
    body = line.rstrip("\r\n")
    ending = line[len(body):]
    indentation = body[: len(body) - len(body.lstrip(" \t"))]
    lines[index] = indentation + new + ending
    return "".join(lines)


def insert_lines_after_unique(
    block: str, anchor: str, additions: tuple[str, ...], label: str
) -> str:
    lines = block.splitlines(keepends=True)
    anchors = [index for index, line in enumerate(lines) if stripped_line(line) == anchor]
    if len(anchors) != 1:
        raise ValueError(f"{label}: expected one anchor, got {len(anchors)}")
    index = anchors[0]
    following = tuple(
        stripped_line(line) for line in lines[index + 1:index + 1 + len(additions)]
    )
    if following == additions:
        return block
    present = {
        addition: sum(stripped_line(line) == addition for line in lines)
        for addition in additions
    }
    if any(present.values()):
        raise ValueError(f"{label}: partial or displaced additions: {present}")
    anchor_line = lines[index]
    body = anchor_line.rstrip("\r\n")
    ending = anchor_line[len(body):]
    if not ending:
        ending = "\r\n" if "\r\n" in block else "\n"
    indentation = body[: len(body) - len(body.lstrip(" \t"))]
    inserted = [indentation + addition + ending for addition in additions]
    lines[index + 1:index + 1] = inserted
    return "".join(lines)


def assignment_block_span(text: str, key: str) -> tuple[int, int]:
    pattern = re.compile(rf"(?m)^[ \t]*{re.escape(key)}[ \t]*=[ \t]*\{{")
    matches = list(pattern.finditer(text))
    if len(matches) != 1:
        raise ValueError(f"{key}: expected one assignment block, got {len(matches)}")
    match = matches[0]
    opening = text.find("{", match.start(), match.end())
    return match.start(), matching_brace(text, opening)


def assignment_block_spans_with_lines(
    text: str, key: str, required_lines: tuple[str, ...]
) -> list[tuple[int, int]]:
    pattern = re.compile(rf"(?m)^[ \t]*{re.escape(key)}[ \t]*=[ \t]*\{{")
    spans: list[tuple[int, int]] = []
    for match in pattern.finditer(text):
        opening = text.find("{", match.start(), match.end())
        end = matching_brace(text, opening)
        candidate = text[match.start():end]
        candidate_lines = {stripped_line(line) for line in candidate.splitlines()}
        if all(required in candidate_lines for required in required_lines):
            spans.append((match.start(), end))
    return spans


def identified_block_span(text: str, kind: str, identifier: str) -> tuple[int, int]:
    pattern = re.compile(rf"(?m)^[ \t]*{re.escape(kind)}[ \t]*=[ \t]*\{{")
    identifier_pattern = re.compile(
        rf"(?m)^[ \t]*id[ \t]*=[ \t]*{re.escape(identifier)}[ \t]*(?:#.*)?\r?$"
    )
    spans: list[tuple[int, int]] = []
    for match in pattern.finditer(text):
        opening = text.find("{", match.start(), match.end())
        end = matching_brace(text, opening)
        if identifier_pattern.search(text[match.start():end]):
            spans.append((match.start(), end))
    if len(spans) != 1:
        raise ValueError(
            f"{kind} {identifier}: expected one identified block, got {len(spans)}"
        )
    return spans[0]


def update_block(
    text: str,
    span: tuple[int, int],
    transform,
) -> str:
    start, end = span
    return text[:start] + transform(text[start:end]) + text[end:]


def state_block_spans(
    text: str, state_id: int, required_lines: tuple[str, ...]
) -> list[tuple[int, int]]:
    pattern = re.compile(rf"(?m)^[ \t]*{state_id}[ \t]*=[ \t]*\{{")
    spans: list[tuple[int, int]] = []
    for match in pattern.finditer(text):
        opening = text.find("{", match.start(), match.end())
        end = matching_brace(text, opening)
        candidate = text[match.start():end]
        candidate_lines = {stripped_line(line) for line in candidate.splitlines()}
        if all(required in candidate_lines for required in required_lines):
            spans.append((match.start(), end))
    return spans


def insert_state_blocks_after(
    text: str,
    anchor_state: int,
    additions: tuple[int, ...],
    required_lines: tuple[str, ...],
    label: str,
) -> str:
    anchor_spans = state_block_spans(text, anchor_state, required_lines)
    if len(anchor_spans) != 1:
        raise ValueError(f"{label}: expected one anchor state block, got {len(anchor_spans)}")
    present = {
        state_id: len(state_block_spans(text, state_id, required_lines))
        for state_id in additions
    }
    if all(count == 1 for count in present.values()):
        return text
    if any(present.values()):
        raise ValueError(f"{label}: partial added state blocks: {present}")

    start, end = anchor_spans[0]
    while end < len(text) and text[end] in " \t":
        end += 1
    if text[end:end + 2] == "\r\n":
        end += 2
    elif text[end:end + 1] in {"\r", "\n"}:
        end += 1
    template = text[start:end]
    header = re.search(rf"(?m)^([ \t]*){anchor_state}([ \t]*=[ \t]*\{{)", template)
    if header is None:
        raise ValueError(f"{label}: cannot identify anchor block header")
    generated: list[str] = []
    for state_id in additions:
        generated_block = (
            template[:header.start()]
            + header.group(1)
            + str(state_id)
            + header.group(2)
            + template[header.end():]
        )
        generated.append(re.sub(r"[ \t]+(?=\r?$)", "", generated_block, flags=re.MULTILINE))
    return text[:end] + "".join(generated) + text[end:]


