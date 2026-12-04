#20261203_kpopmodder: Preserve check_upstream_content localisation queries in the legacy public namespace.
def _rows(raw: bytes) -> dict[str, str]:
    matches = _ROWS.findall(raw.decode("utf-8-sig"))
    result = dict(matches)
    if len(result) != len(matches):
        raise ValueError("duplicate localisation keys")
    return result


