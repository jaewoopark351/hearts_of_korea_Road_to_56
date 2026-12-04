#20261203_kpopmodder: Preserve upstream_us_defense script queries in the legacy public namespace.
def block_span(text: str, key: str) -> tuple[int, int]:
    match = re.search(r'(?m)^[ \t]*' + re.escape(key) + r'\s*=\s*\{', text)
    if match is None:
        raise ValueError(f'US defence missing block: {key}')
    depth, quoted, escaped, comment = 0, False, False, False
    for i in range(match.end() - 1, len(text)):
        char = text[i]
        if comment:
            if char == '\n': comment = False
        elif quoted:
            if escaped: escaped = False
            elif char == '\\': escaped = True
            elif char == '"': quoted = False
        elif char == '#': comment = True
        elif char == '"': quoted = True
        elif char == '{': depth += 1
        elif char == '}':
            depth -= 1
            if depth == 0: return match.start(), i + 1
    raise ValueError(f'US defence unclosed block: {key}')


def identified(text: str, kind: str, identifier: str) -> tuple[int, int]:
    found = []
    for match in re.finditer(r'(?m)^[ \t]*' + kind + r'\s*=\s*\{', text):
        _, end = block_span(text[match.start():], kind)
        end += match.start()
        if re.search(r'(?m)^\s*id\s*=\s*' + re.escape(identifier) + r'\s*$', text[match.start():end]):
            found.append((match.start(), end))
    if len(found) != 1:
        raise ValueError(f'US defence definition is not unique: {identifier}')
    return found[0]


def section(text: str, key: str, *, note: bool = False) -> tuple[int, int]:
    start, end = block_span(text, key)
    if note:
        before = text[:start]
        line = before.rstrip('\r\n').rsplit('\n', 1)[-1]
        if not line.lstrip().startswith('#20261111_kpopmodder:'):
            raise ValueError(f'US defence contributor note missing: {key}')
        start -= len(line) + (2 if before.endswith('\r\n') else 1)
    return start, end


