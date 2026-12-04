#20261203_kpopmodder: Preserve korean_state_split_content localisation outputs in the legacy public namespace.
def _research_locale_output(relative: str, data: bytes) -> bytes:
    if relative not in _RESEARCH_LOCALE_PATHS:
        raise ValueError(f"unreviewed research-location locale: {relative}")
    if not data.startswith(b"\xef\xbb\xbf"):
        raise ValueError(f"research-location locale lost its UTF-8 BOM: {relative}")
    if b"\r\n" in data and b"\n" in data.replace(b"\r\n", b""):
        raise ValueError(f"mixed research-location locale line endings: {relative}")
    text = _text(data)
    locale = "english" if relative.startswith("localisation/english/") else "korean"
    header, separator, body = text.partition("\n")
    if not separator or header != f"\ufeffl_{locale}:":
        raise ValueError(f"research-location locale header changed: {relative}")
    if _RESEARCH_LOCALE_NOTE in text:
        raise ValueError(f"research-location locale update already applied: {relative}")
    seen: set[str] = set()

    def update(match: re.Match) -> str:
        key, value = match.group(2), match.group(3)
        if key not in _RESEARCH_LOCALE_EDITS:
            return match.group()
        if key in seen:
            raise ValueError(f"duplicate research-location tooltip: {relative}: {key}")
        seen.add(key)
        old, new = _RESEARCH_LOCALE_EDITS[key]
        if value.count(old) != 1 or new in value:
            raise ValueError(f"research-location tooltip source changed: {relative}: {key}")
        return match.group(1) + value.replace(old, new, 1) + match.group(4)

    body = _ROW.sub(update, body)
    if seen != set(_RESEARCH_LOCALE_EDITS):
        raise ValueError(f"incomplete research-location tooltip pair: {relative}")
    result = _encode(header + "\n" + _RESEARCH_LOCALE_NOTE + body, data)
    if result.replace(_encode(_RESEARCH_LOCALE_NOTE, data), b"", 1).replace(
            b"$HOK_KOR_STATE_1086$", b"$STATE_920$", 1).replace(
            b"$HOK_KOR_STATE_1028$", b"$STATE_918$", 1) != data:
        raise ValueError(f"research-location locale changed unrelated bytes: {relative}")
    return result


def port_localisation_outputs(read_compat_before: Callable[[str], bytes]) -> dict[str, bytes]:
    """Return the paired port-only presentation change without writing runtime files."""
    return {relative: _research_locale_output(relative, read_compat_before(relative))
            for relative in _RESEARCH_LOCALE_PATHS}


def remove_port_localisation(relative: str, data: bytes, *, before: bytes) -> bytes:
    """Recover exact frozen predecessor bytes after strict forward replay."""
    if _research_locale_output(relative, before) != data:
        raise ValueError(f"research-location locale output drift: {relative}")
    return before
