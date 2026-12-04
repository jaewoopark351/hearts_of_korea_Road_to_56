#20261203_kpopmodder: Preserve validate_port script queries in the legacy public namespace.
def mask_comments(text: str) -> str:
    chars = list(text)
    quoted = False
    escaped = False
    comment = False
    for index, char in enumerate(text):
        if char == "\n":
            comment = False
            continue
        if comment:
            chars[index] = " "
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
            chars[index] = " "
        elif char == '"':
            quoted = True
    return "".join(chars)


def matching_brace(text: str, opening: int) -> int:
    depth = 0
    quoted = False
    escaped = False
    comment = False
    for index in range(opening, len(text)):
        char = text[index]
        if char == "\n":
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
    raise ValueError(f"unclosed brace at {opening}")


def block_depth_at_line_starts(block: str) -> dict[int, int]:
    depths = {0: 0}
    depth = 0
    quoted = False
    escaped = False
    comment = False
    for index, char in enumerate(block):
        if char == "\n":
            comment = False
            depths[index + 1] = depth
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
    return depths


def direct_scalar(block: str, key: str, depth: int = 1) -> str | None:
    depths = block_depth_at_line_starts(block)
    pattern = re.compile(
        rf"(?m)^([ \t]*){re.escape(key)}[ \t]*=[ \t]*(\"[^\"]+\"|[^\s#}}]+)"
    )
    for match in pattern.finditer(mask_comments(block)):
        start = block.rfind("\n", 0, match.start()) + 1
        if depths.get(start) == depth:
            return match.group(2).strip('"')
    return None


def unique_assignment_block(path: Path, key: str, definition_depth: int) -> str:
    text = read_utf8(path)
    clean = mask_comments(text)
    depths = block_depth_at_line_starts(text)
    pattern = re.compile(rf"(?m)^[ \t]*{re.escape(key)}[ \t]*=[ \t]*\{{")
    matches = []
    for match in pattern.finditer(clean):
        line_start = text.rfind("\n", 0, match.start()) + 1
        if depths.get(line_start) == definition_depth:
            matches.append(match)
    if len(matches) != 1:
        raise ValueError(
            f"{relative(path)}: expected one {key} block, got {len(matches)}"
        )
    match = matches[0]
    opening = clean.find("{", match.start(), match.end())
    return text[match.start():matching_brace(text, opening)]


def unique_identified_block(
    path: Path, kind: str, identifier: str, definition_depth: int
) -> str:
    text = read_utf8(path)
    clean = mask_comments(text)
    depths = block_depth_at_line_starts(text)
    pattern = re.compile(rf"(?m)^[ \t]*{re.escape(kind)}[ \t]*=[ \t]*\{{")
    found: list[str] = []
    for match in pattern.finditer(clean):
        line_start = text.rfind("\n", 0, match.start()) + 1
        if depths.get(line_start) != definition_depth:
            continue
        opening = clean.find("{", match.start(), match.end())
        end = matching_brace(text, opening)
        block = text[match.start():end]
        if direct_scalar(block, "id", 1) == identifier:
            found.append(block)
    if len(found) != 1:
        raise ValueError(
            f"{relative(path)}: expected one {kind} {identifier} block, got {len(found)}"
        )
    return found[0]


def structural_depth_at(text: str, offset: int) -> int:
    depth = 0
    quoted = False
    escaped = False
    comment = False
    for char in text[:offset]:
        if char == "\n":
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
    return depth


def scalar_values_at_depth(block: str, key: str, depth: int) -> list[str]:
    clean = mask_comments(block)
    pattern = re.compile(
        rf"(?<![A-Za-z0-9_]){re.escape(key)}[ \t]*=[ \t]*"
        r"(\"(?:\\.|[^\"])*\"|[A-Za-z0-9_.:-]+)"
    )
    values: list[str] = []
    for match in pattern.finditer(clean):
        if structural_depth_at(block, match.start()) != depth:
            continue
        values.append(match.group(1).strip('"'))
    return values


def numeric_values_at_depth(block: str, key: str, depth: int) -> list[int]:
    values = scalar_values_at_depth(block, key, depth)
    if any(not value.isdigit() for value in values):
        raise ValueError(f"{key}: expected only numeric values, got {values}")
    return [int(value) for value in values]


def assignment_blocks_at_depth(block: str, key: str, depth: int) -> list[str]:
    clean = mask_comments(block)
    pattern = re.compile(
        rf"(?<![A-Za-z0-9_]){re.escape(key)}[ \t]*=[ \t]*\{{"
    )
    found: list[str] = []
    for match in pattern.finditer(clean):
        if structural_depth_at(block, match.start()) != depth:
            continue
        opening = clean.find("{", match.start(), match.end())
        found.append(block[match.start():matching_brace(block, opening)])
    return found


#20261107_kpopmodder: Count mandatory successor predicates through AND only; OR and NOT never satisfy full-region acquisition.
def conjunctive_numeric_values(block: str, key: str) -> list[int]:
    values = numeric_values_at_depth(block, key, 1)
    for conjunction in assignment_blocks_at_depth(block, "AND", 1):
        values.extend(conjunctive_numeric_values(conjunction, key))
    return values


def unique_nested_block(block: str, key: str, depth: int, label: str) -> str:
    found = assignment_blocks_at_depth(block, key, depth)
    if len(found) != 1:
        raise ValueError(f"{label}: expected one {key} block, got {len(found)}")
    return found[0]


def unique_named_nested_block(
    block: str,
    key: str,
    name_key: str,
    name_value: str,
    depth: int,
    label: str,
) -> str:
    found = [
        candidate
        for candidate in assignment_blocks_at_depth(block, key, depth)
        if scalar_values_at_depth(candidate, name_key, 1) == [name_value]
    ]
    if len(found) != 1:
        raise ValueError(
            f"{label}: expected one {key} block with {name_key}={name_value}, "
            f"got {len(found)}"
        )
    return found[0]


def require_nested_event_call(block: str, event_id: str, label: str) -> None:
    event_call = unique_nested_block(block, "country_event", 1, label)
    if scalar_values_at_depth(event_call, "id", 1) != [event_id]:
        raise ValueError(f"{label}: expected country_event id {event_id}")
    if scalar_values_at_depth(event_call, "days", 1) != ["1"]:
        raise ValueError(f"{label}: expected a one-day event delay")


def matching_state_scopes(
    block: str,
    *,
    scalars: tuple[tuple[str, tuple[str, ...]], ...] = (),
    nested_scalars: tuple[tuple[str, str, str], ...] = (),
) -> list[int]:
    clean = mask_comments(block)
    pattern = re.compile(r"(?m)^[ \t]*([0-9]+)[ \t]*=[ \t]*\{")
    found: list[int] = []
    for match in pattern.finditer(clean):
        if structural_depth_at(block, match.start()) != 1:
            continue
        opening = clean.find("{", match.start(), match.end())
        end = matching_brace(block, opening)
        candidate = block[match.start():end]
        if not all(
            scalar_values_at_depth(candidate, key, 1) == list(expected)
            for key, expected in scalars
        ):
            continue
        if not all(
            len(nested := assignment_blocks_at_depth(candidate, nested_key, 1)) == 1
            and scalar_values_at_depth(nested[0], scalar_key, 1) == [expected]
            for nested_key, scalar_key, expected in nested_scalars
        ):
            continue
        found.append(int(match.group(1)))
    return found


def state_scope_scalar_uses(block: str, key: str) -> list[tuple[int, str]]:
    clean = mask_comments(block)
    pattern = re.compile(r"(?m)^[ \t]*([0-9]+)[ \t]*=[ \t]*\{")
    found: list[tuple[int, str]] = []
    for match in pattern.finditer(clean):
        opening = clean.find("{", match.start(), match.end())
        end = matching_brace(block, opening)
        candidate = block[match.start():end]
        for value in scalar_values_at_depth(candidate, key, 1):
            found.append((int(match.group(1)), value))
    return found


def delete_unit_state_values(block: str) -> list[int]:
    values: list[int] = []
    for unit_block in assignment_blocks_at_depth(block, "delete_unit", 1):
        states = numeric_values_at_depth(unit_block, "state", 1)
        if len(states) != 1:
            raise ValueError(f"delete_unit: expected one state, got {states}")
        values.extend(states)
    return values


def require_state_set(
    result: Validation,
    label: str,
    values: list[int],
    expected: frozenset[int] = MANCHURIA_STATE_IDS,
) -> None:
    actual = set(values)
    duplicates = sorted(state_id for state_id in actual if values.count(state_id) > 1)
    missing = sorted(expected - actual)
    extra = sorted(actual - expected)
    if missing or extra or duplicates:
        result.error(
            f"{label}: reviewed state coverage mismatch; "
            f"missing={missing} extra={extra} duplicates={duplicates}"
        )


