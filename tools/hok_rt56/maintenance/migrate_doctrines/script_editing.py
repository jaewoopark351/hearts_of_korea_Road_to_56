#20261203_kpopmodder: Preserve migrate_doctrines script editing in the legacy public namespace.
def normalized_source(path: Path) -> tuple[str, bool, str]:
    data = path.read_bytes()
    bom = data.startswith(b"\xef\xbb\xbf")
    text = (data[3:] if bom else data).decode("utf-8")
    if "\r" in text.replace("\r\n", ""):
        raise ValueError(f"unsupported lone CR in {path}")
    newline = "\r\n" if "\r\n" in text else "\n"
    return text.replace("\r\n", "\n"), bom, newline


def encode_like(text: str, bom: bool, newline: str) -> bytes:
    payload = text.replace("\n", newline).encode("utf-8")
    return (b"\xef\xbb\xbf" if bom else b"") + payload


def replace_once(text: str, old: str, new: str, label: str) -> str:
    count = text.count(old)
    if count != 1:
        raise ValueError(f"{label}: expected one migration anchor, found {count}")
    return text.replace(old, new, 1)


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
    raise ValueError(f"unclosed block at offset {opening}")


def set_technology_blocks(text: str) -> list[str]:
    blocks = []
    pattern = re.compile(r"(?m)^[ \t]*set_technology[ \t]*=[ \t]*\{")
    for match in pattern.finditer(text):
        opening = text.find("{", match.start(), match.end())
        blocks.append(text[match.start():matching_brace(text, opening)])
    return blocks


