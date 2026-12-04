#20261203_kpopmodder: Preserve upstream_us_defense event transforms in the legacy public namespace.
def merge_events(before: bytes, donor_before: bytes, donor_after: bytes) -> bytes:
    text = before.decode('utf-8')
    newline = '\r\n' if b'\r\n' in before else '\n'
    old, new = (data.decode('utf-8').replace('\r\n', '\n').replace('\n', newline)
                for data in (donor_before, donor_after))
    for identifier in ('kor_events.45', 'kor_events.46', 'kor_events.47'):
        a, b = identified(old, 'country_event', identifier)
        c, d = identified(new, 'country_event', identifier)
        x, y = identified(text, 'country_event', identifier)
        normalize = lambda chunk: re.sub(r'(\bid\s*=\s*)KOR_events\.(46|47)\b', r'\1kor_events.\2', chunk)
        if text[x:y] != normalize(old[a:b]):
            raise ValueError(f'US defence event predecessor drift: {identifier}')
        text = text[:x] + normalize(new[c:d]) + text[y:]
    return text.encode('utf-8')


