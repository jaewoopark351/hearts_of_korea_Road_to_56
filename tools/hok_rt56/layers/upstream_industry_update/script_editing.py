#20261203_kpopmodder: Preserve upstream_industry_update script editing in the legacy public namespace.
def map_states(text: str) -> str:
    text = re.sub(r'(\bHoK state )(\d+)\b',
                  lambda m: m[1] + str(STATE_MAP.get(int(m[2]), int(m[2]))), text)
    text = re.sub(r'(?m)^(\s*)(\d+)(\s*=\s*\{)',
                  lambda m: m[1] + str(STATE_MAP.get(int(m[2]), int(m[2]))) + m[3], text)
    return re.sub(r'(\bstate\s*=\s*)(\d+)\b',
                  lambda m: m[1] + str(STATE_MAP.get(int(m[2]), int(m[2]))), text)


def block_span(text: str, key: str, start: int = 0) -> tuple[int, int]:
    match = re.search(r'(?m)^[ \t]*' + re.escape(key) + r'\s*=\s*\{', text[start:])
    if match is None:
        raise ValueError(f'industry missing block: {key}')
    begin = start + match.start()
    opening = start + match.end() - 1
    depth, quoted, escaped, comment = 0, False, False, False
    for i in range(opening, len(text)):
        char = text[i]
        if comment:
            if char == '\n': comment = False
            continue
        if quoted:
            if escaped: escaped = False
            elif char == '\\': escaped = True
            elif char == '"': quoted = False
            continue
        if char == '#': comment = True
        elif char == '"': quoted = True
        elif char == '{': depth += 1
        elif char == '}':
            depth -= 1
            if depth == 0: return begin, i + 1
    raise ValueError(f'industry unclosed block: {key}')


def reward(text: str, focus_id: str) -> tuple[int, int]:
    matches = list(re.finditer(r'(?m)^\s*id\s*=\s*' + re.escape(focus_id) + r'\s*$', text))
    if len(matches) != 1:
        raise ValueError(f'industry focus ID is not unique: {focus_id}')
    return block_span(text, 'completion_reward', matches[0].end())


def source_text(group: str, name: str) -> str:
    return (SNAPSHOT / group / name).read_bytes().decode('utf-8-sig').replace('\r\n', '\n')


