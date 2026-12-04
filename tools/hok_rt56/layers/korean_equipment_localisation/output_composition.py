#20261203_kpopmodder: Preserve korean_equipment_localisation output composition in the legacy public namespace.
def preview_outputs() -> dict[str, bytes]:
    verify_inputs()
    config = lock()
    result = {}
    for locale in LOCALES:
        source = entries(original_bytes(locale), locale)
        if any(key not in source for key in (*CONFLICT_KEYS, *GUARD_KEYS)) or any(key in source for key in ADDITIONAL_KEYS):
            raise ValueError(f'equipment original key inventory drift: {locale}')
        additions = config['new_values'][locale]
        if set(additions) != set(ADDITIONAL_KEYS):
            raise ValueError(f'equipment successor-name scope drift: {locale}')
        rows = [f'l_{locale}:', NOTE]
        for key in CONFLICT_KEYS:
            version, value = source[key]
            rows.append(f' {key}:{version} "{value}"')
        for key in ADDITIONAL_KEYS:
            value = additions[key]
            if not value or '"' in value or '\n' in value or TOKENS.search(value):
                raise ValueError(f'equipment invalid successor name: {locale}/{key}')
            rows.append(f' {key}:0 "{value}"')
        data = ('\r\n'.join(rows) + '\r\n').encode('utf-8-sig')
        parsed = entries(data, locale)
        if tuple(parsed) != (*CONFLICT_KEYS, *ADDITIONAL_KEYS):
            raise ValueError('equipment override key order/scope drift')
        if locale == 'english' and re.search(r'[\u1100-\u11ff\u3130-\u318f\uac00-\ud7ff]', data.decode('utf-8-sig')):
            raise ValueError('Korean text in equipment English output')
        result[output_path(locale)] = _merge_korean_host(parsed) if locale == 'korean' else data
    english, korean = (entries(result[output_path(locale)], locale) for locale in LOCALES)
    for key in english:
        if english[key][0] != korean[key][0] or Counter(TOKENS.findall(english[key][1])) != Counter(TOKENS.findall(korean[key][1])):
            raise ValueError(f'equipment paired version/token drift: {key}')
    result[DESCRIPTOR] = descriptor_bytes()
    return result


@lru_cache(maxsize=1)
def build_outputs() -> dict[str, bytes]:
    outputs = preview_outputs()
    for relative, data in outputs.items():
        record = lock()['outputs'][relative]
        expected_class = 'OVERRIDE' if relative == DESCRIPTOR else ('THREE_WAY_MERGE' if relative == output_path('korean') else 'ADD')
        if record['classification'] != expected_class or sha(data) != record['sha256'] or len(data) != record['size']:
            raise ValueError(f'equipment registered output drift: {relative}')
    return outputs


