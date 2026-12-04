#20261203_kpopmodder: Preserve build_east_asia_overrides script editing in the legacy public namespace.
def match_closing_brace(text: str, opening: int) -> int:
    depth = 0
    in_quote = False
    escaped = False
    in_comment = False
    for index in range(opening, len(text)):
        char = text[index]
        if in_comment:
            if char == "\n":
                in_comment = False
            continue
        if in_quote:
            if escaped:
                escaped = False
            elif char == "\\":
                escaped = True
            elif char == '"':
                in_quote = False
            continue
        if char == "#":
            in_comment = True
        elif char == '"':
            in_quote = True
        elif char == "{":
            depth += 1
        elif char == "}":
            depth -= 1
            if depth == 0:
                return index + 1
            if depth < 0:
                break
    raise BuildError(f"unclosed block starting at offset {opening}")


def assignment_blocks(text: str, key: str) -> list[tuple[int, int]]:
    pattern = re.compile(rf"(?m)^[ \t]*{re.escape(key)}[ \t]*=[ \t]*\{{")
    result: list[tuple[int, int]] = []
    for match in pattern.finditer(text):
        opening = text.find("{", match.start(), match.end())
        result.append((match.start(), match_closing_brace(text, opening)))
    return result


def identified_block(text: str, kind: str, identifier: str) -> tuple[int, int]:
    matches: list[tuple[int, int]] = []
    id_pattern = re.compile(
        rf"(?m)^[ \t]*id[ \t]*=[ \t]*{re.escape(identifier)}[ \t]*(?:#.*)?$"
    )
    for start, end in assignment_blocks(text, kind):
        if id_pattern.search(text[start:end]):
            matches.append((start, end))
    if len(matches) != 1:
        raise BuildError(f"expected one {kind} id={identifier}, found {len(matches)}")
    return matches[0]


def named_block(text: str, key: str) -> tuple[int, int]:
    matches = assignment_blocks(text, key)
    if len(matches) != 1:
        raise BuildError(f"expected one block {key}, found {len(matches)}")
    return matches[0]


def replace_named_block(text: str, key: str, replacement: str) -> str:
    start, end = named_block(text, key)
    return text[:start] + replacement + text[end:]


def replace_exact(text: str, old: str, new: str, expected: int, label: str) -> str:
    count = text.count(old)
    if count != expected:
        raise BuildError(f"{label}: expected {expected} matches, found {count}")
    return text.replace(old, new)


def replace_numeric_token(text: str, old: int, new: int) -> str:
    return re.sub(rf"(?<![0-9]){old}(?![0-9])", str(new), text)


def expand_command_sequence(
    text: str,
    command: str,
    existing: tuple[int, ...],
    additions: tuple[int, ...],
    expected: int,
    label: str,
) -> str:
    parts = [
        rf"(?P<indent>^[ \t]*){re.escape(command)}[ \t]*=[ \t]*{existing[0]}[ \t]*$"
    ]
    parts.extend(
        rf"(?P=indent){re.escape(command)}[ \t]*=[ \t]*{state_id}[ \t]*$"
        for state_id in existing[1:]
    )
    pattern = re.compile("\n".join(parts), re.MULTILINE)
    matches = list(pattern.finditer(text))
    if len(matches) != expected:
        raise BuildError(f"{label}: expected {expected} sequences, found {len(matches)}")

    def expand(match: re.Match[str]) -> str:
        indent = match.group("indent")
        suffix = "".join(f"\n{indent}{command} = {state_id}" for state_id in additions)
        return match.group(0) + suffix

    return pattern.sub(expand, text)


def clone_filtered_blocks(
    text: str,
    key: str,
    predicate,
    new_ids: tuple[int, ...],
    expected: int,
    label: str,
) -> str:
    matches = [item for item in assignment_blocks(text, key) if predicate(text[item[0] : item[1]])]
    if len(matches) != expected:
        raise BuildError(f"{label}: expected {expected} blocks, found {len(matches)}")
    for start, end in reversed(matches):
        block = text[start:end]
        clones = "\n".join(replace_numeric_token(block, int(key), value) for value in new_ids)
        text = text[:end] + "\n" + clones + text[end:]
    return text


def replace_state_assignments(
    text: str,
    mapping: dict[int, tuple[int, ...]],
    expected_each: int,
    label: str,
) -> str:
    replacements: list[tuple[int, int, str]] = []
    for old, new_ids in mapping.items():
        blocks = assignment_blocks(text, str(old))
        if len(blocks) != expected_each:
            raise BuildError(
                f"{label}: state {old} expected {expected_each} assignment blocks, found {len(blocks)}"
            )
        for start, end in blocks:
            block = text[start:end]
            replacement = "\n".join(replace_numeric_token(block, old, new) for new in new_ids)
            replacements.append((start, end, replacement))
    for start, end, replacement in sorted(replacements, reverse=True):
        text = text[:start] + replacement + text[end:]
    return text


def replace_inner_block(outer: str, key: str, transform) -> str:
    start, end = named_block(outer, key)
    return outer[:start] + transform(outer[start:end]) + outer[end:]


def validate_braces(text: str, label: str) -> None:
    depth = 0
    in_quote = False
    escaped = False
    in_comment = False
    for char in text:
        if in_comment:
            if char == "\n":
                in_comment = False
            continue
        if in_quote:
            if escaped:
                escaped = False
            elif char == "\\":
                escaped = True
            elif char == '"':
                in_quote = False
            continue
        if char == "#":
            in_comment = True
        elif char == '"':
            in_quote = True
        elif char == "{":
            depth += 1
        elif char == "}":
            depth -= 1
            if depth < 0:
                raise BuildError(f"{label}: closing brace without opener")
    if depth or in_quote:
        raise BuildError(f"{label}: unbalanced braces/quotes (depth={depth}, quote={in_quote})")


