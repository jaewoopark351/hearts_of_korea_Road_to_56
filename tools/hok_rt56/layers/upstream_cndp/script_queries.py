#20261203_kpopmodder: Preserve upstream_cndp script queries in the legacy public namespace.
class _Token(NamedTuple):
    value: str
    start: int
    end: int


class _Block(NamedTuple):
    start: int
    opening: int
    closing: int
    end: int


def _tokens(text: str) -> list[_Token]:
    return [_Token(m.group(), m.start(), m.end()) for m in _TOKEN.finditer(text)
            if not m.group().startswith("#")]


def _blocks(text: str, key: str) -> list[_Block]:
    tokens = _tokens(text)
    result = []
    for index, token in enumerate(tokens[:-2]):
        if token.value != key or [t.value for t in tokens[index + 1:index + 3]] != ["=", "{"]:
            continue
        depth = 0
        for closing in tokens[index + 2:]:
            depth += closing.value == "{"
            depth -= closing.value == "}"
            if depth == 0:
                result.append(_Block(token.start, tokens[index + 2].start, closing.start, closing.end))
                break
        else:
            raise ValueError(f"unclosed CNDP block: {key}")
    return result


def _one(text: str, key: str) -> _Block:
    matches = _blocks(text, key)
    if len(matches) != 1:
        raise ValueError(f"expected exactly one CNDP block {key}, found {len(matches)}")
    return matches[0]


def _focus(text: str) -> _Block:
    matches = [block for block in _blocks(text, "focus")
               if re.search(r"(?m)^\s*id\s*=\s*" + FOCUS_ID + r"\s*$", text[block.start:block.end])]
    if len(matches) != 1:
        raise ValueError("CNDP focus ID is missing or duplicated")
    return matches[0]


def _newline(text: str) -> str:
    return "\r\n" if "\r\n" in text else "\n"


def _lines_like(text: str, template: str) -> str:
    return text.replace("\r\n", "\n").replace("\n", _newline(template))


def _read(donor_root: Path, relative: str) -> bytes:
    return (Path(donor_root) / relative).read_bytes()


def _values(text: str, key: str) -> list[str]:
    tokens = _tokens(text)
    return [tokens[i + 2].value for i in range(len(tokens) - 2)
            if tokens[i].value == key and tokens[i + 1].value == "="]


