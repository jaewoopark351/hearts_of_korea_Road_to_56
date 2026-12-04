#20261203_kpopmodder: Preserve upstream_democratic_support focus transforms in the legacy public namespace.
def focus_output() -> bytes:
    current = previous_bytes(FOCUS)
    newline = b'\r\n' if b'\r\n' in current else b'\n'
    current = current.replace(b'\r\n', b'\n')
    before, after = (source(FOCUS, stage).replace(b'\r\n', b'\n') for stage in ('before', 'after'))
    for identifier in CHANGED_FOCUSES:
        start, end = span(before, identifier, focus=True)
        old = before[start:end]
        start, end = span(current, identifier, focus=True)
        if current[start:end] != old:
            raise ValueError(f'democratic focus has an unreviewed RT56 delta: {identifier}')
        start_new, end_new = span(after, identifier, focus=True)
        current = current[:start] + b'\t' + NOTE.encode() + b'\n' + after[start_new:end_new] + current[end:]
    start, end = span(after, NEW_FOCUS, focus=True)
    new = after[start:end]
    _, anchor_end = span(current, 'KOR_begin_rearmament', focus=True)
    current = current[:anchor_end] + b'\n\t' + NOTE.encode() + b'\n' + new + current[anchor_end:]
    return current.replace(b'\n', newline)


