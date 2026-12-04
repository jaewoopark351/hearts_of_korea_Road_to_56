#20261203_kpopmodder: Preserve korean_equipment_localisation host contract in the legacy public namespace.
def _manifests(acf: str, item: str) -> list[str]:
    blocks = re.findall('"' + re.escape(item) + r'"\s*\{([^{}]+)\}', acf)
    return [value for block in blocks for value in re.findall(r'"(?:latest_)?manifest"\s*"(\d+)"', block)]


def verify_inputs() -> None:
    config = lock()
    manifest = json.loads(frozen('source-manifest.json', config['source_manifest_sha256']))
    for record in manifest['files'].values():
        frozen(record['snapshot'], record['sha256'])
    for locale in LOCALES:
        original = original_bytes(locale)
        if (ROOT / original_path(locale)).read_bytes() != original:
            raise ValueError(f'preserved HOK equipment source drift: {locale}')
    for relative, record in config['physical_inputs'].items():
        actual = (Path(config['roots'][record['provider']]) / record['relative']).read_bytes()
        if sha(actual) != record['sha256']:
            raise ValueError(f'equipment physical source drift: {record["provider"]}/{relative}')
    host = Path(config['roots']['rt56'])
    acf = (host.parents[2] / 'appworkshop_394360.acf').read_text(encoding='utf-8-sig')
    for item, expected in config['workshop_manifests'].items():
        values = _manifests(acf, item)
        if len(values) < 2 or any(value != expected for value in values):
            raise ValueError(f'equipment installed/latest manifest drift: {item}')
    game = json.loads((Path(config['roots']['vanilla']) / 'launcher-settings.json').read_text(encoding='utf-8-sig'))
    if game['version'] != config['game_version']:
        raise ValueError('equipment installed game-version drift')


