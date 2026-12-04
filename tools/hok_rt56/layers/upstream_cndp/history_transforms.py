#20261203_kpopmodder: Preserve upstream_cndp history transforms in the legacy public namespace.
def _history(base: bytes, donor_root: Path) -> bytes:
    text = base.decode("utf-8")
    if COUNTRY_FLAG in text:
        raise ValueError("CNDP new-game marker already present in base history")
    source = _read(donor_root, HISTORY).decode("utf-8")
    if _values(source, "set_country_flag").count(COUNTRY_FLAG) != 1:
        raise ValueError("donor CNDP new-game marker is missing or duplicated")
    matches = list(re.finditer(r"(?m)^\ufeff?capital[ \t]*=[ \t]*525[ \t]*\r?\n", text))
    if len(matches) != 1:
        raise ValueError("unexpected KOR initial capital anchor")
    position = matches[0].end()
    nl = _newline(text)
    addition = nl + _HISTORY_NOTE + nl + "set_country_flag = " + COUNTRY_FLAG + nl
    return (text[:position] + addition + text[position:]).encode("utf-8")


