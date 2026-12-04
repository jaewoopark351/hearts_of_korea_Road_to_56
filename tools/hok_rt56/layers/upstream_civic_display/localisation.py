#20261203_kpopmodder: Preserve upstream_civic_display localisation in the legacy public namespace.
def _locale_header(text: str, note: str) -> str:
    lines = text.splitlines(keepends=True)
    if not lines or not re.fullmatch("\ufeffl_(?:english|korean):\n", lines[0]):
        raise ValueError("civic localisation requires its existing BOM and locale header")
    if note in text:
        raise ValueError("civic display note already present")
    lines.insert(1, note + "\n")
    return "".join(lines)


def _state_locale(relative: str, base: str, donor_root: Path) -> str:
    donor = _text((donor_root / relative).read_bytes())
    rows = _rows(donor)
    if not set(_KEYS) <= rows.keys() or set(_KEYS) & _rows(base).keys():
        raise ValueError("missing donor or already defined civic display keys")
    if not base.endswith("\n"):
        raise ValueError("civic localisation ancestor requires its existing final newline")
    values = _ENGLISH if relative in _STATE_LOCALES[:1] else rows
    #20261108_kpopmodder: Preserve the donor's substitution and numeric colour tokens in actual English text.
    for key in _KEYS[5:]:
        tokens = lambda value: re.findall(r"\$[^$]+\$|\[\?[^]]+\]|§.", value)
        if tokens(values[key]) != tokens(rows[key]):
            raise ValueError(f"civic display substitution tokens differ: {key}")
    result = _locale_header(base, _LOCALE_NOTE)
    result += "".join(f' {key}:0 "{values[key]}"\n' for key in _KEYS)
    return result


def _school_locale(relative: str, base: str, donor_root: Path) -> str:
    korean_relative = _SCHOOL_LOCALES[1]
    donor_value = _rows(_text((donor_root / korean_relative).read_bytes()))[_SCHOOL_KEY]
    if "경기·전라남북·충청남북" not in donor_value or "경기·전라북도·충청남도" not in donor_value:
        raise ValueError("unreviewed civic education region description")
    english = relative == _SCHOOL_LOCALES[0]
    old = _SCHOOL_ENGLISH_OLD if english else _SCHOOL_KOREAN_OLD
    new = _SCHOOL_ENGLISH_NEW if english else donor_value
    if _rows(base).get(_SCHOOL_KEY) != old:
        raise ValueError("civic education description differs from the reviewed port ancestor")
    old_line, new_line = (f' {_SCHOOL_KEY}:0 "{value}"' for value in (old, new))
    if base.count(old_line) != 1:
        raise ValueError("civic education description is not unique")
    return _locale_header(base.replace(old_line, new_line), _SCHOOL_NOTE)


