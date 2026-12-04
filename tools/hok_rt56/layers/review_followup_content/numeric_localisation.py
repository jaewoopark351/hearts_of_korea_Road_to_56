#20261203_kpopmodder: Preserve review_followup_content numeric localisation in the legacy public namespace.
def _locale(relative: str, data: bytes, newline: bytes) -> bytes:
    locale = "english" if relative == LOCALE_PATHS[0] else "korean"
    header = b"\xef\xbb\xbf" + f"l_{locale}:".encode() + newline
    if not data.startswith(header) or not data.endswith(newline):
        raise ValueError("civic locale requires its existing BOM, header and final newline")
    if CHAEBOL_CHANGE_KEY.encode() in data or _LOCALE_NOTE.encode() in data:
        raise ValueError("chaebol numeric display localisation already present")
    for key, value in _EXISTING_DISPLAY_VALUES.items():
        row = f' {key}:0 "{value}"'.encode("utf-8") + newline
        if data.count(row) != 1:
            raise ValueError(f"reviewed civic numeric localisation differs: {key}")
    result = header + _LOCALE_NOTE.encode() + newline + data[len(header):]
    return result + f' {CHAEBOL_CHANGE_KEY}:0 "{CHAEBOL_CHANGE_VALUE}"'.encode("utf-8") + newline


