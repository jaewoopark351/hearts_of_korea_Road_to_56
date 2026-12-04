#20261203_kpopmodder: Preserve upstream_cndp geographic projection in the legacy public namespace.
def _map_geography(text: str) -> str:
    """Map numeric state scopes, highlight targets and province fields only."""
    tokens = _tokens(text)
    edits = []
    for index, token in enumerate(tokens):
        if not token.value.isdecimal():
            continue
        value = int(token.value)
        if index + 2 < len(tokens) and [t.value for t in tokens[index + 1:index + 3]] == ["=", "{"]:
            if value not in STATE_MAP:
                raise ValueError(f"unreviewed CNDP numeric state scope: {value}")
            mapped = STATE_MAP[value]
        elif index >= 2 and tokens[index - 1].value == "=" and tokens[index - 2].value in {"state", "province"}:
            mapping = STATE_MAP if tokens[index - 2].value == "state" else PROVINCE_MAP
            if tokens[index - 2].value == "state" and value not in mapping:
                raise ValueError(f"unreviewed CNDP highlighted state: {value}")
            mapped = mapping.get(value, value)
        else:
            continue
        if mapped != value:
            edits.append((token.start, token.end, str(mapped)))
    for start, end, replacement in reversed(edits):
        text = text[:start] + replacement + text[end:]
    # These donor notes name state scopes, not logical-ID suffixes or provinces.
    return re.sub(r"(?m)(^\s*#20261108_kpopmodder: Develop state )(\d+)( independently)",
                  lambda m: m[1] + str(STATE_MAP[int(m[2])]) + m[3], text)


