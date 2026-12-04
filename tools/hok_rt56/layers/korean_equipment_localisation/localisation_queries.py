#20261203_kpopmodder: Preserve korean_equipment_localisation localisation queries in the legacy public namespace.
def entries(data: bytes, locale: str) -> dict[str, tuple[str, str]]:
    if not data.startswith(b'\xef\xbb\xbfl_' + locale.encode() + b':'):
        raise ValueError(f'equipment locale BOM/header drift: {locale}')
    result = {}
    for number, line in enumerate(data.decode('utf-8-sig').splitlines(), 1):
        if not line.strip() or line.lstrip().startswith('#') or line == f'l_{locale}:':
            continue
        match = ROW.fullmatch(line)
        if match is None or match[1] in result:
            raise ValueError(f'equipment invalid/duplicate entry: {locale}:{number}')
        result[match[1]] = (match[2], match[3])
    return result


