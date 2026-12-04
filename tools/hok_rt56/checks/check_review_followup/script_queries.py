#20261203_kpopmodder: Preserve check_review_followup script queries in the legacy public namespace.
def _newline(payload: bytes) -> bytes:
    if b"\r\n" in payload:
        remainder = payload.replace(b"\r\n", b"")
        _require(b"\r" not in remainder and b"\n" not in remainder,
                 "mixed follow-up text line endings")
        return b"\r\n"
    _require(b"\r" not in payload, "unsupported follow-up text line ending")
    return b"\n"


def _tokens(payload: bytes) -> list[tuple[str, int, int]]:
    """Tokenise bytes without discarding quoted strings or their escapes."""
    tokens = []
    position = 3 if payload.startswith(b"\xef\xbb\xbf") else 0
    while position < len(payload):
        match = _LEXER.match(payload, position)
        _require(match is not None, f"unreadable script token at byte {position}")
        assert match is not None
        if match.lastgroup not in {"space", "comment"}:
            tokens.append((match.group().decode("utf-8"), match.start(), match.end()))
        position = match.end()
    return tokens


def _closing(tokens: list[tuple[str, int, int]], opening: int) -> int:
    _require(tokens[opening][0] == "{", "script block lacks opening brace")
    depth = 0
    for index in range(opening, len(tokens)):
        token = tokens[index][0]
        if token == "{":
            depth += 1
        elif token == "}":
            depth -= 1
            if depth == 0:
                return index
    raise ValueError("unclosed script block")


def _helpers(tokens: list[tuple[str, int, int]]) -> dict[str, tuple[int, int]]:
    helpers = {}
    depth = 0
    for index, (token, _start, _end) in enumerate(tokens):
        if depth == 0 and token in _CHANGES:
            _require(token not in helpers and index + 2 < len(tokens)
                     and [item[0] for item in tokens[index + 1:index + 3]] == ["=", "{"],
                     f"missing or duplicated legacy helper: {token}")
            helpers[token] = (index + 3, _closing(tokens, index + 2))
        if token == "{":
            depth += 1
        elif token == "}":
            depth -= 1
            _require(depth >= 0, "unexpected script closing brace")
    _require(depth == 0 and set(helpers) == set(_CHANGES),
             "legacy civic helper inventory or script balance changed")
    return helpers


def _helper_commands(tokens: list[tuple[str, int, int]], bounds: tuple[int, int]) -> list[tuple[int, int]]:
    commands = []
    start, stop = bounds
    for index in range(start, stop):
        if tokens[index][0] != "add_to_variable":
            continue
        _require(index + 2 < stop
                 and [token[0] for token in tokens[index + 1:index + 3]] == ["=", "{"],
                 "unexpected legacy variable-effect syntax")
        closing = _closing(tokens, index + 2)
        _require(closing < stop, "variable effect escapes legacy helper")
        commands.append((index + 3, closing))
    return commands


