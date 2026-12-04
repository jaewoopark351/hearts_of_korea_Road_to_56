#20261203_kpopmodder: Preserve upstream_democratic_support localisation in the legacy public namespace.
def translations() -> dict[str, str]:
    raw = frozen('english-translations.json', lock()['translation_sha256'])
    result = json.loads(raw)
    if len(result) != 26: raise ValueError('democratic English key inventory drift')
    return result


def locale_output(name: str) -> bytes:
    raw = previous_bytes(name) if name in OLD else source(name)
    newline = b'\r\n' if b'\r\n' in raw else b'\n'
    header = b'l_english:' if '/english/' in name else b'l_korean:'
    raw = replace_once(raw, header + newline, header + newline + NOTE.encode() + newline, name + '/note')
    target_keys = set(translations())
    donor = source(name)
    # Only donor-changed values are permitted to replace the existing translated focus file.
    if name in OLD:
        old_values = dict(re.findall(rb'(?m)^\s*([^#\s:]+):\d*\s*"(.*)"\r?$', source(name, 'before')))
        values = dict(re.findall(rb'(?m)^\s*([^#\s:]+):\d*\s*"(.*)"\r?$', donor))
        target_keys = {key.decode() for key,value in values.items() if old_values.get(key) != value}
    for key in sorted(target_keys):
        pattern = rb'(?m)^(\s*' + re.escape(key.encode()) + rb':\d*\s*")(.*)("\r?$)'
        match = re.search(pattern, donor)
        if match is None:
            if name in OLD: raise ValueError(f'democratic donor locale key absent: {key}')
            continue
        value = translations()[key].encode() if '/english/' in name else match[2]
        found = list(re.finditer(pattern, raw))
        if len(found) != 1: raise ValueError(f'ambiguous democratic locale: {name}/{key}')
        hit = found[0]
        raw = raw[:hit.start(2)] + value + raw[hit.end(2):]
    return raw


