#20261203_kpopmodder: Preserve prune_non_korean_content script editing in the legacy public namespace.
def matching_brace(text: str, opening: int) -> int:
    depth = 0
    quoted = False
    escaped = False
    comment = False
    for index in range(opening, len(text)):
        char = text[index]
        if comment:
            if char in "\r\n":
                comment = False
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
    raise PruneError(f"unclosed block at offset {opening}")


def block_spans(text: str, key: str) -> list[tuple[int, int]]:
    pattern = re.compile(rf"(?m)^[ \t]*{re.escape(key)}[ \t]*=[ \t]*\{{")
    result = []
    for match in pattern.finditer(text):
        opening = text.find("{", match.start(), match.end())
        result.append((match.start(), matching_brace(text, opening)))
    return result


def remove_named_block(text: str, key: str) -> str:
    spans = block_spans(text, key)
    if len(spans) != 1:
        raise PruneError(f"expected one donor block {key}, found {len(spans)}")
    start, end = spans[0]
    while end < len(text) and text[end] in " \t\r\n":
        end += 1
    return text[:start] + text[end:]


