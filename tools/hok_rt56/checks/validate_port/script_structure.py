#20261203_kpopmodder: Preserve validate_port script structure in the legacy public namespace.
def scan_structure(path: Path, result: Validation) -> None:
    try:
        text = read_utf8(path)
    except UnicodeDecodeError as exc:
        result.error(f"{relative(path)}: not valid UTF-8 ({exc})")
        return

    depth = 0
    quoted = False
    escaped = False
    comment = False
    line = 1
    opening_lines: list[int] = []
    for char in text:
        if char == "\n":
            line += 1
            if comment:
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
            opening_lines.append(line)
        elif char == "}":
            if depth == 0:
                result.error(f"{relative(path)}:{line}: unmatched closing brace")
                return
            depth -= 1
            opening_lines.pop()
    if quoted:
        result.error(f"{relative(path)}:{line}: unterminated quoted string")
    if depth:
        result.error(
            f"{relative(path)}:{opening_lines[-1]}: {depth} unclosed brace(s) at EOF"
        )


def check_script_structure(result: Validation) -> None:
    files = iter_script_files()
    before = len(result.errors)
    for path in files:
        scan_structure(path, result)
    if len(result.errors) == before:
        result.passed(f"Paradox-script structure: {len(files)} UTF-8 files balanced")


