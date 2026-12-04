#20261203_kpopmodder: Preserve build_korean_assets text editing in the legacy public namespace.
def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest().upper()


def sha256(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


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


def replace_count(text: str, old: str, new: str, expected: int, label: str) -> str:
    count = text.count(old)
    if count != expected:
        raise ValueError(f"{label}: expected {expected} occurrence(s), found {count}")
    return text.replace(old, new)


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


def block_spans(text: str, key: str) -> list[tuple[int, int]]:
    pattern = re.compile(
        rf"(?m)^[ \t]*{re.escape(key)}[ \t]*=[ \t\r\n]*\{{"
    )
    spans = []
    for match in pattern.finditer(text):
        opening = text.find("{", match.start(), match.end())
        spans.append((match.start(), matching_brace(text, opening)))
    return spans


def named_block_span(text: str, key: str, name: str) -> tuple[int, int]:
    name_pattern = re.compile(rf"\bname[ \t]*=[ \t]*\"{re.escape(name)}\"")
    matches = []
    for start, end in block_spans(text, key):
        if name_pattern.search(text[start:end]):
            matches.append((start, end))
    if len(matches) != 1:
        raise ValueError(f"{key} {name!r}: expected one block, found {len(matches)}")
    return matches[0]


def first_block_span(text: str, key: str) -> tuple[int, int]:
    spans = block_spans(text, key)
    if not spans:
        raise ValueError(f"missing {key} block")
    return spans[0]


