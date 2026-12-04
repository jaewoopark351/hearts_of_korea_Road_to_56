#20261203_kpopmodder: Preserve upstream_democratic_support input contracts in the legacy public namespace.
def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest().upper()


def canonical_name(relative: str | Path) -> str:
    path = (ROOT / Path(str(relative).replace('\\', '/'))).resolve()
    name = path.relative_to(ROOT.resolve()).as_posix()
    return next((p for p in PATHS if p.casefold() == name.casefold()), name)


@lru_cache(maxsize=1)
def lock() -> dict:
    result = json.loads(LOCK_PATH.read_text(encoding='utf-8'))
    if (result.get('format') != 1 or result.get('revision') != '2026-11-20-democratic-support-v1'
            or result.get('base_commit') != '9a01955785bcdd827c9c85522537a0bfc57ed654'
            or result.get('source_commit') != 'f180bc8089e2a17f310b1fafa091d3f152063df3'
            or result.get('ancestor_commit') != '0c19f58fa7a9ff898196dcdbe46edfd0ad5fdbbc'
            or set(result.get('outputs', {})) != PATHS):
        raise ValueError('unreviewed democratic revision, source or output inventory')
    japanese = result['outputs'][JAPANESE_EFFECTS]
    if (japanese.get('source_adaptation') != JAPANESE_NONLEADER_ADAPTATION
            or japanese.get('integration_predecessor_sha256') != JAPANESE_PRE_ADAPTATION_SHA256
            or japanese.get('integration_predecessor_size') != 851):
        raise ValueError('unreviewed Japanese nonleader adaptation predecessor')
    return result


def frozen(relative: str, expected: str, size: int | None = None) -> bytes:
    path = (SNAPSHOT / relative).resolve()
    path.relative_to(SNAPSHOT.resolve())
    data = path.read_bytes()
    if sha(data) != expected or (size is not None and len(data) != size):
        raise ValueError(f'democratic frozen input drift: {relative}')
    return data


@lru_cache(maxsize=1)
def manifest() -> dict:
    config = lock()
    result = json.loads(frozen('source-manifest.json', config['source_manifest_sha256']))
    if (result['source_commit'] != config['source_commit']
            or result['ancestor_commit'] != config['ancestor_commit']
            or result['compatibility_base_commit'] != config['base_commit']
            or set(result['sources']) != PATHS or set(result['predecessors']) != OLD):
        raise ValueError('democratic source manifest contract drift')
    for name, pair in result['sources'].items():
        if set(pair) != ({'before', 'after'} if name in OLD else {'after'}):
            raise ValueError(f'democratic source pair drift: {name}')
        for stage, record in pair.items():
            if record['snapshot'] != ('before/' if stage == 'before' else 'runtime/') + name:
                raise ValueError(f'democratic source path drift: {name}')
            frozen(record['snapshot'], record['sha256'], record['size'])
    for name, record in result['predecessors'].items():
        if record['snapshot'] != 'compat_before/' + name:
            raise ValueError(f'democratic predecessor path drift: {name}')
        frozen(record['snapshot'], record['sha256'], record['size'])
    for record in result['documents'].values():
        frozen(record['snapshot'], record['sha256'], record['size'])
    for reference in config['references'].values():
        path = Path(reference['original_path'])
        raw = path.read_bytes()
        if sha(raw) != reference['sha256'] or len(raw) != reference['size']:
            raise ValueError(f'democratic current host/schema drift: {path}')
    host = Path(config['rt56_root'])
    acf = (host.parents[2] / 'appworkshop_394360.acf').read_text(encoding='utf-8-sig')
    entries = re.findall(r'"820260968"\s*\{([^{}]+)\}', acf)
    versions = [v for entry in entries for v in re.findall(r'"(?:latest_)?manifest"\s*"(\d+)"', entry)]
    if len(versions) < 2 or any(v != config['workshop_manifest'] for v in versions):
        raise ValueError('democratic installed/latest RT56 manifest drift')
    version = json.loads((Path(config['vanilla_root']) / 'launcher-settings.json').read_text(encoding='utf-8-sig'))['version']
    if version != config['game_version']:
        raise ValueError('democratic installed game-version drift')
    for name in PATHS - OLD:
        if any((Path(config[provider + '_root']) / name).exists() for provider in ('rt56', 'vanilla')):
            raise ValueError(f'democratic unreviewed host path collision: {name}')
    return result


def source(name: str, stage: str = 'after') -> bytes:
    record = manifest()['sources'][name][stage]
    return frozen(record['snapshot'], record['sha256'], record['size'])


def previous_bytes(name: str) -> bytes:
    record = manifest()['predecessors'][name]
    return frozen(record['snapshot'], record['sha256'], record['size'])


