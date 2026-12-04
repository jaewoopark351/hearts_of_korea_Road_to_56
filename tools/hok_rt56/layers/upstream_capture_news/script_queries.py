#20261203_kpopmodder: Preserve upstream_capture_news script queries in the legacy public namespace.
def block_end(raw: bytes, opening: int) -> int:
    depth, quoted, escaped, comment = 0, False, False, False
    for index in range(opening, len(raw)):
        char = raw[index]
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
    raise ValueError('unclosed capture-news source block')


def trigger_span(raw: bytes, identifier: str, *, note: bool = False) -> tuple[int, int]:
    matches = []
    for event in re.finditer(rb'(?m)^news_event\s*=\s*\{', raw):
        end = block_end(raw, raw.index(b'{', event.start(), event.end()))
        body = raw[event.start():end]
        event_id = re.search(rb'(?m)^\s*id\s*=\s*([^\s#]+)', body)
        if event_id is not None and event_id[1].decode() == identifier:
            matches.append((event.start(), body))
    if len(matches) != 1: raise ValueError(f'capture-news event inventory drift: {identifier}')
    offset, body = matches[0]
    triggers = list(re.finditer(rb'(?m)^\ttrigger\s*=\s*\{', body))
    if len(triggers) != 1: raise ValueError(f'capture-news trigger inventory drift: {identifier}')
    trigger = triggers[0]
    start = offset + trigger.start()
    end = block_end(raw, raw.index(b'{', start, offset + trigger.end()))
    if note:
        line_end = start - 1 if raw[start - 1:start] == b'\n' else start
        line_start = raw.rfind(b'\n', 0, line_end) + 1
        if not raw[line_start:line_end].startswith(b'\t#20261112_kpopmodder: '):
            raise ValueError(f'capture-news source contributor note missing: {identifier}')
        start = line_start
    return start, end


