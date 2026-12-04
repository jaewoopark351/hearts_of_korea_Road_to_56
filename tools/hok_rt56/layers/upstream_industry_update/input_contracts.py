#20261203_kpopmodder: Preserve upstream_industry_update input contracts in the legacy public namespace.
def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest().upper()


def canonical_name(relative: str | Path) -> str:
    name = str(relative).replace('\\', '/')
    return next((path for path in PATHS if path.casefold() == name.casefold()), name)


@lru_cache(maxsize=1)
def lock() -> dict:
    config = json.loads(LOCK_PATH.read_text(encoding='utf-8'))
    if (config.get('format') != 1 or config.get('revision') != '2026-11-10-industry-v1'
            or config.get('base_commit') != '287c5a22f264075bac65505e0a3e9d8a29ff24f3'
            or config.get('source_commit') != '596b221bb994d93fce552d3ee1ba70fa9b5640f1'
            or set(config.get('outputs', {})) != PATHS
            or tuple(config.get('focus_ids', ())) != FOCUS_IDS
            or {int(k):v for k,v in config.get('state_mapping', {}).items()} != STATE_MAP):
        raise ValueError('unreviewed industry update revision, source, inventory or map')
    return config


def frozen(relative: str, expected: str) -> bytes:
    path = (SNAPSHOT / relative).resolve()
    path.relative_to(SNAPSHOT.resolve())
    data = path.read_bytes()
    if sha(data) != expected:
        raise ValueError(f'industry frozen input drift: {relative}')
    return data


def previous_bytes(relative: str) -> bytes:
    name = canonical_name(relative)
    record = lock()['outputs'][name]
    if record['previous_snapshot'] != 'compat_before/' + name:
        raise ValueError(f'industry ancestor path drift: {name}')
    return frozen(record['previous_snapshot'], record['previous_sha256'])


def verify_inputs() -> None:
    config = lock()
    manifest = json.loads(frozen('source-manifest.json', config['source_manifest_sha256']))
    for name, record in manifest['sources'].items():
        frozen('donor_head/' + name, record['before_sha256'])
        frozen('donor_worktree/' + name, record['after_sha256'])
    for record in manifest['translation_sources'].values():
        frozen(record['copy'], record['sha256'])
    for name in PATHS:
        previous_bytes(name)
    for name, record in config['host_inputs'].items():
        path = Path(config[record['provider'] + '_root']) / name
        if sha(path.read_bytes()) != record['sha256']:
            raise ValueError(f'industry host/schema drift: {name}')
    host = Path(config['rt56_root'])
    acf = (host.parents[2] / 'appworkshop_394360.acf').read_text(encoding='utf-8-sig')
    entries = re.findall(r'"820260968"\s*\{([^{}]+)\}', acf)
    manifests = [m for entry in entries for m in re.findall(r'"(?:latest_)?manifest"\s*"(\d+)"', entry)]
    if len(manifests) < 2 or any(value != config['workshop_manifest'] for value in manifests):
        raise ValueError('industry RT56 installed/latest manifest drift')
    game = json.loads((Path(config['vanilla_root']) / 'launcher-settings.json').read_text(encoding='utf-8-sig'))
    if game['version'] != config['game_version']:
        raise ValueError('industry installed game-version drift')


