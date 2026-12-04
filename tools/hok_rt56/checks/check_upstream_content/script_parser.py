#20261203_kpopmodder: Preserve check_upstream_content script parser in the legacy public namespace.
@dataclass(frozen=True)
class Entry:
    key: str | None
    op: str | None
    value: str | tuple["Entry", ...]


def parse(data: bytes | str) -> tuple[Entry, ...]:
    """Keep duplicate keys, anonymous list values, operators and effect order."""
    text = data.decode("utf-8-sig") if isinstance(data, bytes) else data.lstrip("\ufeff")
    tokens = []
    end = 0
    for match in _LEX.finditer(text):
        if text[end:match.start()].strip():
            raise ValueError("unrecognised Clausewitz source between tokens")
        end = match.end()
        if not match[0].startswith("#"):
            tokens.append(match[0])
    if text[end:].strip():
        raise ValueError("unrecognised Clausewitz source suffix")
    position = 0

    def block(nested: bool) -> tuple[Entry, ...]:
        nonlocal position
        result = []
        while position < len(tokens):
            key = tokens[position]
            position += 1
            if key == "}":
                if not nested:
                    raise ValueError("unexpected closing brace")
                return tuple(result)
            if key == "{":
                result.append(Entry(None, None, block(True)))
                continue
            if position < len(tokens) and tokens[position] in {"=", "<", ">", "<=", ">=", "!=", "?="}:
                op = tokens[position]
                position += 1
                if position == len(tokens):
                    raise ValueError("missing assignment value")
                value = tokens[position]
                position += 1
                if value == "}":
                    raise ValueError("closing brace used as assignment value")
                result.append(Entry(key, op, block(True) if value == "{" else value))
            else:
                result.append(Entry(None, None, key))
        if nested:
            raise ValueError("unclosed Clausewitz block")
        return tuple(result)

    return block(False)


