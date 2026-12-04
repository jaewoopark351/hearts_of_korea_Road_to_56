#20261203_kpopmodder: Preserve upstream_us_defense input contracts in the legacy public namespace.
def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest().upper()


def canonical_name(relative: str | Path) -> str:
    path = Path(str(relative).replace('\\', '/'))
    resolved = (ROOT / path).resolve()
    name = resolved.relative_to(ROOT.resolve()).as_posix()
    return next((p for p in PATHS if p.casefold() == name.casefold()), name)


@lru_cache(maxsize=1)
def lock() -> dict:
    config = json.loads(LOCK_PATH.read_text(encoding='utf-8'))
    if (config.get('format') != 1 or config.get('revision') != '2026-11-11-us-defense-v1'
            or config.get('base_commit') != '39e8e7e5bc3dbdcf52d8c8acc04a92c97cd0b2f5'
            or config.get('source_commit') != 'e2009b635d79c80a67fed0370d5fe36a823b656f'
            or set(config.get('outputs', {})) != PATHS):
        raise ValueError('unreviewed US defence revision, source or output inventory')
    for name, record in config['outputs'].items():
        expected = 'THREE_WAY_MERGE' if name in OLD else 'ASSET_COPY' if name.endswith('.dds') else 'ADD'
        if (record['classification'] != expected
                or not re.fullmatch('[A-F0-9]{64}', record['sha256']) or record['size'] <= 0
                or (name in OLD and (record.get('previous_snapshot') != 'compat_before/' + name
                    or not re.fullmatch('[A-F0-9]{64}', record.get('previous_sha256', ''))))
                or (name not in OLD and record.get('previous_sha256') is not None)):
            raise ValueError(f'unreviewed US defence output contract: {name}')
    return config


def frozen(relative: str, expected: str, size: int | None = None) -> bytes:
    path = (SNAPSHOT / relative).resolve()
    path.relative_to(SNAPSHOT.resolve())
    data = path.read_bytes()
    if sha(data) != expected or (size is not None and len(data) != size):
        raise ValueError(f'US defence frozen input drift: {relative}')
    return data


def previous_bytes(relative: str | Path) -> bytes:
    record = lock()['outputs'][canonical_name(relative)]
    return frozen(record['previous_snapshot'], record['previous_sha256'])


@lru_cache(maxsize=1)
def manifest() -> dict:
    config = lock()
    result = json.loads(frozen('source-manifest.json', config['source_manifest_sha256']))
    if set(result['sources']) != PATHS or set(result['ancestors']) != OLD:
        raise ValueError('US defence source inventory drift')
    for group in ('sources', 'ancestors', 'documents'):
        for name, record in result[group].items():
            prefix = {'sources': 'runtime/', 'ancestors': 'donor_head/', 'documents': 'documents/'}[group]
            if record['snapshot'] != prefix + name:
                raise ValueError(f'US defence source path drift: {name}')
            frozen(record['snapshot'], record['sha256'], record['size'])
    translation = result['translation']
    if translation['snapshot'] != 'translation_source/' + ENGLISH:
        raise ValueError('US defence English source path drift')
    frozen(translation['snapshot'], translation['sha256'], translation['size'])
    for name in OLD:
        previous_bytes(name)
    for name, record in result['host_inputs'].items():
        if record['provider'] not in ('rt56', 'vanilla'):
            raise ValueError(f'US defence host provider drift: {name}')
        base = Path(config[record['provider'] + '_root']).resolve()
        path = (base / name).resolve()
        path.relative_to(base)
        raw = path.read_bytes()
        if sha(raw) != record['sha256'] or len(raw) != record['size']:
            raise ValueError(f'US defence host/schema drift: {name}')
    host = Path(config['rt56_root'])
    acf = (host.parents[2] / 'appworkshop_394360.acf').read_text(encoding='utf-8-sig')
    entries = re.findall(r'"820260968"\s*\{([^{}]+)\}', acf)
    versions = [v for e in entries for v in re.findall(r'"(?:latest_)?manifest"\s*"(\d+)"', e)]
    if len(versions) < 2 or any(v != config['workshop_manifest'] for v in versions):
        raise ValueError('US defence installed/latest RT56 manifest drift')
    game = json.loads((Path(config['vanilla_root']) / 'launcher-settings.json').read_text(encoding='utf-8-sig'))
    if game['version'] != config['game_version']:
        raise ValueError('US defence installed game-version drift')
    for name in PATHS - OLD:
        if any((Path(config[p + '_root']) / name).exists() for p in ('rt56', 'vanilla')):
            raise ValueError(f'US defence unreviewed host path collision: {name}')
    return result


