#20261203_kpopmodder: Preserve upstream_us_defense focus transforms in the legacy public namespace.
def merge_focus(before: bytes, donor_before: bytes, donor_after: bytes) -> bytes:
    text = before.decode('utf-8')
    newline = '\r\n' if b'\r\n' in before else '\n'
    old, new = (data.decode('utf-8').replace('\r\n', '\n').replace('\n', newline)
                for data in (donor_before, donor_after))
    for identifier in ('KOR_rok_us_mutual_defense_treaty', 'KOR_usfk'):
        a, b = identified(old, 'focus', identifier)
        c, d = identified(new, 'focus', identifier)
        x, y = identified(text, 'focus', identifier)
        u, v = section(old[a:b], 'completion_reward')
        p, q = section(text[x:y], 'completion_reward')
        n, m = section(new[c:d], 'completion_reward', note=True)
        if text[x+p:x+q] != old[a+u:a+v]:
            raise ValueError(f'US defence focus predecessor drift: {identifier}')
        text = text[:x+p] + new[c+n:c+m] + text[x+q:]
    x, y = identified(text, 'focus', 'KOR_katusa')
    c, d = identified(new, 'focus', 'KOR_katusa')
    if re.search(r'(?m)^\s*available\s*=', text[x:y]):
        raise ValueError('US defence KATUSA already has an availability block')
    n, m = section(new[c:d], 'available', note=True)
    anchor, _ = block_span(text[x:y], 'ai_will_do')
    return (text[:x+anchor] + new[c+n:c+m] + newline + text[x+anchor:]).encode('utf-8')


