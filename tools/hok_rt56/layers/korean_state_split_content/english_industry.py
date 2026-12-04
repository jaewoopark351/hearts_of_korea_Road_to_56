#20261203_kpopmodder: Preserve korean_state_split_content english industry in the legacy public namespace.
def _english_industry(data: bytes, before: bytes, after: bytes, reverse: bool) -> bytes:
    previous_rows = {m.group(2): m.group(3) for m in _ROW.finditer(_text(before))}
    next_rows = {m.group(2): m.group(3) for m in _ROW.finditer(_text(after))}
    changed = {key for key in previous_rows.keys() | next_rows.keys()
               if previous_rows.get(key) != next_rows.get(key)}
    if changed != set(_ENGLISH_EDITS) or _INDUSTRY_NOTE not in _text(after):
        raise ValueError("unreviewed donor industry localisation delta")
    text = _text(data)
    if reverse:
        if text.count(_INDUSTRY_NOTE) != 1:
            raise ValueError("missing state-split English contributor note")
        text = text.replace(_INDUSTRY_NOTE, "", 1)
    else:
        if _INDUSTRY_NOTE in text:
            raise ValueError("state-split English contributor note already present")
        header, body = text.split("\n", 1)
        text = header + "\n" + _INDUSTRY_NOTE + body
    seen = set()

    def update(match: re.Match) -> str:
        key, value = match.group(2), match.group(3)
        if key not in _ENGLISH_EDITS:
            return match.group()
        if key in seen:
            raise ValueError(f"duplicate industry localisation key: {key}")
        seen.add(key)
        for old, new in _ENGLISH_EDITS[key]:
            if reverse:
                old, new = new, old
            if value.count(old) != 1:
                raise ValueError(f"unreviewed English industry fragment: {key}")
            value = value.replace(old, new, 1)
        return match.group(1) + value + match.group(4)

    text = _ROW.sub(update, text)
    if seen != set(_ENGLISH_EDITS):
        raise ValueError("incomplete English industry localisation keys")
    return _encode(text, data)


