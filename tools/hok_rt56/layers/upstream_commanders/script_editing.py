#20261203_kpopmodder: Preserve upstream_commanders script editing in the legacy public namespace.
def replace_once(data: bytes, before: bytes, after: bytes, label: str) -> bytes:
    if data.count(before) != 1: raise ValueError(f'ambiguous commander delta: {label}')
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
    raise ValueError('unclosed commander source block')


def named_block(data: bytes, identifier: str) -> tuple[int, int]:
    hits = list(re.finditer(rb'(?m)^\t' + re.escape(identifier.encode()) + rb'\s*=\s*\{', data))
    if len(hits) != 1: raise ValueError(f'ambiguous commander character: {identifier}')
    hit = hits[0]
    return hit.start(), block_end(data, data.index(b'{', hit.start(), hit.end()))


