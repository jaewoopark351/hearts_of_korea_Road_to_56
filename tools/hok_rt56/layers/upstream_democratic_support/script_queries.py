#20261203_kpopmodder: Preserve upstream_democratic_support script queries in the legacy public namespace.
def replace_once(data: bytes, before: bytes, after: bytes, label: str) -> bytes:
    if data.count(before) != 1:
        raise ValueError(f'ambiguous democratic delta: {label}')
    return data.replace(before, after, 1)


def block_end(data: bytes, opening: int) -> int:
    depth, quoted, escaped, comment = 0, False, False, False
    for index in range(opening, len(data)):
        char = data[index]
        if comment:
            if char in (10, 13): comment = False
        elif quoted:
            if escaped: escaped = False
            elif char == 92: escaped = True
            elif char == 34: quoted = False
        elif char == 35: comment = True
        elif char == 34: quoted = True
        elif char == 123: depth += 1
        elif char == 125:
            depth -= 1
            if depth == 0: return index + 1
    raise ValueError('unclosed democratic block')


def span(data: bytes, identifier: str, *, focus: bool = False) -> tuple[int, int]:
    pattern = (rb'(?m)^\tfocus = \{\n\t\tid = ' + re.escape(identifier.encode()) + rb'\s*\n'
        if focus else rb'(?m)^[\t ]*' + re.escape(identifier.encode()) + rb'\s*=\s*\{')
    matches = list(re.finditer(pattern, data))
    if len(matches) != 1: raise ValueError(f'ambiguous democratic block: {identifier}')
    hit = matches[0]
    return hit.start(), block_end(data, data.index(b'{', hit.start(), hit.end()))


