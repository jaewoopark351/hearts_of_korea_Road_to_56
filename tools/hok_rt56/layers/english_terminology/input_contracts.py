#20261203_kpopmodder: Preserve english_terminology input contracts in the legacy public namespace.
def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest().upper()


def canonical_name(relative: str | Path) -> str:
    name = str(relative).replace('\\', '/')
    return next((path for path in PATHS if path.casefold() == name.casefold()), name)


@lru_cache(maxsize=1)
def lock() -> dict:
    config = json.loads(LOCK_PATH.read_text(encoding='utf-8'))
    if (config.get('format') != 1 or config.get('revision') != '2026-11-09-chaebol-english-v1'
            or config.get('base_commit') != '95d801fddf8f98fe3641860c2cffa976fb91f5b5'
            or set(config.get('outputs', {})) != PATHS
            or sum(len(record['edits']) for record in config['outputs'].values()) != 43):
        raise ValueError('unreviewed English terminology revision or inventory')
    return config


def previous_bytes(relative: str) -> bytes:
    name = canonical_name(relative)
    record = lock()['outputs'][name]
    expected = SNAPSHOT.relative_to(ROOT).as_posix() + '/before/' + name
    if record['previous_snapshot'] != expected:
        raise ValueError(f'English terminology ancestor path drift: {name}')
    path = (ROOT / expected).resolve()
    path.relative_to(SNAPSHOT.resolve())
    data = path.read_bytes()
    if sha(data) != record['previous_sha256'] or len(data) != record['previous_size']:
        raise ValueError(f'English terminology frozen ancestor drift: {name}')
    return data


def verify_inputs() -> None:
    config = lock()
    #20261120_kpopmodder: Prove the later bilingual democratic delta before checking preserved Korean ancestry.
    from upstream_democratic_support import historical_bytes as democratic_historical
    for name, record in config['outputs'].items():
        previous_bytes(name)
        korean = name.replace('/english/', '/korean/').replace('_l_english.yml', '_l_korean.yml')
        if record['preserved_korean_path'] != korean or sha(democratic_historical(korean, (ROOT / korean).read_bytes())) != record['preserved_korean_sha256']:
            raise ValueError(f'English terminology changed its Korean counterpart: {name}')
    host = Path(config['rt56_root'])
    acf = (host.parents[2] / 'appworkshop_394360.acf').read_text(encoding='utf-8-sig')
    entries = re.findall(r'"820260968"\s*\{([^{}]+)\}', acf)
    manifests = [m for entry in entries for m in re.findall(r'"(?:latest_)?manifest"\s*"(\d+)"', entry)]
    if len(manifests) < 2 or any(value != config['workshop_manifest'] for value in manifests):
        raise ValueError('English terminology RT56 installed/latest manifest drift')
    game = json.loads((Path(config['vanilla_root']) / 'launcher-settings.json').read_text(encoding='utf-8-sig'))
    if game['version'] != config['game_version']:
        raise ValueError('English terminology installed game-version drift')


