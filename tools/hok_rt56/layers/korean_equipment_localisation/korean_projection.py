#20261203_kpopmodder: Preserve korean_equipment_localisation korean projection in the legacy public namespace.
def _korean_projection(data: bytes, *, has_note: bool) -> bytes:
    lines = data.decode('utf-8-sig').splitlines(keepends=True)
    if has_note:
        if len(lines) < 2 or lines[1] != NOTE + '\n':
            raise ValueError('equipment Korean merge contributor note drift')
        del lines[1]
    seen = set()
    for index, line in enumerate(lines):
        match = ROW.fullmatch(line.removesuffix('\n').removesuffix('\r'))
        if match and match[1] in (*CONFLICT_KEYS, *ADDITIONAL_KEYS):
            if match[1] in seen:
                raise ValueError('equipment Korean merge repeated target')
            seen.add(match[1])
            lines[index] = line[:match.start(3)] + '<HOK_KOR_EQUIPMENT_VALUE>' + line[match.end(3):]
    if seen != set(CONFLICT_KEYS) | set(ADDITIONAL_KEYS):
        raise ValueError('equipment Korean merge target coverage drift')
    return ''.join(lines).encode('utf-8-sig')


def verify_korean_merge(before: bytes, after: bytes, names: dict[str, tuple[str, str]]) -> None:
    source, merged = entries(before, 'korean'), entries(after, 'korean')
    if (len(source) != lock()['korean_host_merge']['entry_count'] or source.keys() != merged.keys()
            or {key for key in source if key.startswith('KOR_')} != names.keys()
            or sum(not key.startswith('KOR_') for key in source) != lock()['korean_host_merge']['preserved_non_kor_count']):
        raise ValueError('equipment Korean merged host key inventory drift')
    for key, value in source.items():
        if merged[key] != names.get(key, value):
            raise ValueError(f'equipment Korean merged value drift: {key}')
    if {key for key in source if source[key] != merged[key]} != names.keys():
        raise ValueError('equipment Korean merge semantic delta is not exactly the seventeen reviewed names')
    if _korean_projection(before, has_note=False) != _korean_projection(after, has_note=True):
        raise ValueError('equipment Korean merge changed bytes beyond its seventeen values and contributor note')


def _merge_korean_host(names: dict[str, tuple[str, str]]) -> bytes:
    before = korean_host_bytes()
    lines = before.decode('utf-8-sig').splitlines(keepends=True)
    for index, line in enumerate(lines):
        match = ROW.fullmatch(line.removesuffix('\n').removesuffix('\r'))
        if match and match[1] in names:
            version, value = names[match[1]]
            if version != match[2]:
                raise ValueError('equipment Korean host target version differs from HOK')
            lines[index] = line[:match.start(3)] + value + line[match.end(3):]
    if not lines or lines[0] != 'l_korean:\n' or any(line.rstrip('\r\n') == NOTE for line in lines):
        raise ValueError('equipment Korean host header or original note drift')
    lines.insert(1, NOTE + '\n')
    after = ''.join(lines).encode('utf-8-sig')
    verify_korean_merge(before, after, names)
    return after


#20261110_kpopmodder: Derive the descriptor from its exact immutable Git bytes and admit only the reviewed dependency insertion.
