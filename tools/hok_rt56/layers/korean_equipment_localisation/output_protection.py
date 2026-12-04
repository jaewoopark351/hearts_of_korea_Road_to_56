#20261203_kpopmodder: Preserve korean_equipment_localisation output protection in the legacy public namespace.
def intentional_duplicate(locale: str, key: str, paths: set[str]) -> bool:
    """Admit only the proven original/override pair; never arbitrary collisions."""
    locale = locale.removeprefix('l_')
    if locale not in LOCALES or key not in CONFLICT_KEYS:
        return False
    canonical = {str(path).replace('\\', '/') for path in paths}
    if canonical != {original_path(locale), output_path(locale)}:
        return False
    original = original_bytes(locale)
    if (ROOT / original_path(locale)).read_bytes() != original:
        return False
    outputs = build_outputs()
    if (ROOT / output_path(locale)).read_bytes() != outputs[output_path(locale)]:
        return False
    old = entries(original, locale)
    new = entries(outputs[output_path(locale)], locale)
    return old[key] == new[key]


def preflight(outputs: dict[str, bytes]) -> None:
    if set(outputs) != set(lock()['outputs']):
        raise ValueError('equipment writer output inventory drift')
    for relative, data in outputs.items():
        record = lock()['outputs'][relative]
        if sha(data) != record['sha256'] or len(data) != record['size']:
            raise ValueError(f'unregistered proposed equipment or descriptor bytes: {relative}')
        path = ROOT / relative
        if path.exists() and path.read_bytes() != data:
            if relative != DESCRIPTOR or path.read_bytes() != descriptor_before():
                raise ValueError(f'refusing independently changed equipment output: {relative}')
        if relative == DESCRIPTOR and not path.is_file():
            raise ValueError('equipment descriptor unexpectedly missing or not a regular file')
    #20261110_kpopmodder: Retire only exact generated predecessor files, preserving the active English path and any independent edit.
    for relative, record in lock()['superseded_outputs'].items():
        path = ROOT / relative
        if path.exists():
            raw = path.read_bytes()
            if sha(raw) != record['sha256'] or len(raw) != record['size']:
                raise ValueError(f'refusing independently changed superseded equipment output: {relative}')


