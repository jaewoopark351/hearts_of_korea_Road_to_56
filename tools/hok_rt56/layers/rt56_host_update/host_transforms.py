#20261203_kpopmodder: Preserve rt56_host_update host transforms in the legacy public namespace.
def bookmark_output(host: bytes, before: bytes) -> bytes:
    from build_shared_overrides import find_indented_block
    text, previous = host.decode('utf-8-sig'), before.decode('utf-8-sig')
    start, end = find_indented_block(previous, 'KOR')
    korean = previous[start:end]
    if 'history = "KOR_GATHERING_STORM_DESC"' not in korean:
        raise ValueError('previous Korean bookmark identity drift')
    if re.search(r'(?m)^\s*KOR\s*=\s*\{', text):
        raise ValueError('new host already owns a Korean bookmark')
    newline = '\r\n' if '\r\n' in text else '\n'
    korean = korean.replace('\r\n', '\n').replace('\n', newline)
    anchor = '\t\tCAN = {' + newline
    if text.count(anchor) != 1:
        raise ValueError('new host bookmark insertion anchor drift')
    return text.replace(anchor, korean + newline * 2 + anchor, 1).encode('utf-8')


def mio_output(host: bytes) -> bytes:
    from build_shared_overrides import block_spans
    text = host.decode('utf-8-sig')
    newline = '\r\n' if '\r\n' in text else '\n'
    spans = block_spans(text, 'generic_tank_organization', top_level=True)
    if len(spans) != 1:
        raise ValueError('new host tank MIO inventory drift')
    start, end = spans[0]
    block = text[start:end]
    anchor = '\tallowed = {' + newline
    if block.count(anchor) != 1 or 'tag = KOR' in block:
        raise ValueError('new host tank MIO Korean ownership changed')
    addition = '\t\tNOT = { tag = KOR } # HOK provides dedicated tank MIOs' + newline
    return (text[:start] + block.replace(anchor, anchor + addition, 1) + text[end:]).encode('utf-8')


