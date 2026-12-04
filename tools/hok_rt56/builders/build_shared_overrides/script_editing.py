#20261203_kpopmodder: Preserve build_shared_overrides script editing in the legacy public namespace.
def read_text(path: Path) -> str:
    return path.read_bytes().decode("utf-8-sig")


def newline_of(text: str) -> str:
    return "\r\n" if "\r\n" in text else "\n"


def normalize_newlines(text: str, newline: str) -> str:
    return text.replace("\r\n", "\n").replace("\r", "\n").replace("\n", newline)


def matching_brace(text: str, opening: int) -> int:
    if text[opening] != "{":
        raise ValueError(f"not an opening brace at {opening}")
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
                return index
            if depth < 0:
                break
    raise ValueError(f"unclosed block beginning at {opening}")


def validate_balanced(text: str, label: Path) -> None:
    depth = 0
    quoted = False
    escaped = False
    comment = False
    for line_number, line in enumerate(text.splitlines(keepends=True), start=1):
        for char in line:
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
                if depth < 0:
                    raise ValueError(f"extra closing brace in {label} at line {line_number}")
    if quoted:
        raise ValueError(f"unterminated quote in {label}")
    if depth:
        raise ValueError(f"unbalanced braces in {label}: final depth {depth}")


def block_spans(text: str, key: str, *, top_level: bool) -> list[tuple[int, int]]:
    indent = "" if top_level else r"[ \t]*"
    pattern = re.compile(rf"(?m)^{indent}{re.escape(key)}\s*=\s*\{{")
    spans = []
    for match in pattern.finditer(text):
        opening = text.find("{", match.start(), match.end())
        closing = matching_brace(text, opening)
        spans.append((match.start(), closing + 1))
    return spans


def one_block(text: str, key: str, *, top_level: bool = True) -> str:
    spans = block_spans(text, key, top_level=top_level)
    if len(spans) != 1:
        raise ValueError(f"expected one {key!r} block, found {len(spans)}")
    start, end = spans[0]
    return text[start:end]


