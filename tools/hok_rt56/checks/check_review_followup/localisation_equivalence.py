#20261203_kpopmodder: Preserve check_review_followup localisation equivalence in the legacy public namespace.
def _check_locale(name: str, before: bytes, after: bytes) -> None:
    newline = _newline(before)
    locale = "english" if name == ENGLISH else "korean"
    header = b"\xef\xbb\xbf" + ("l_" + locale + ":").encode("ascii") + newline
    _require(before.startswith(header) and after.startswith(header),
             f"follow-up localisation BOM/header changed: {name}")
    _require(before.endswith(newline) and _newline(after) == newline,
             f"follow-up localisation line endings changed: {name}")
    note = LOCALE_NOTE.encode("utf-8") + newline
    row = f' {CHANGE_KEY}:0 "{CHANGE_VALUE}"'.encode("utf-8") + newline
    _require(CHANGE_KEY.encode() not in before and LOCALE_NOTE.encode() not in before,
             f"follow-up locale ancestor already contains the new key/note: {name}")
    _require(after.count(CHANGE_KEY.encode()) == 1 and after.count(note) == 1
             and after[len(header):].startswith(note) and after.endswith(row),
             f"follow-up locale must add one neutral key and one header note: {name}")
    restored = header + after[len(header) + len(note):-len(row)]
    _require(restored == before,
             f"follow-up locale changed existing keys, values, comments or bytes: {name}")


