#20261203_kpopmodder: Preserve upstream_capture_news input contracts in the legacy public namespace.
def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest().upper()


def canonical_name(relative: str | Path) -> str:
    path = (ROOT / Path(str(relative).replace('\\', '/'))).resolve()
    name = path.relative_to(ROOT.resolve()).as_posix()
    return EVENTS if name.casefold() == EVENTS.casefold() else name


@lru_cache(maxsize=1)
def lock() -> dict:
    config = json.loads(LOCK_PATH.read_text(encoding='utf-8'))
    if (config.get('format') != 1 or config.get('revision') != '2026-11-12-capture-news-v1'
            or config.get('base_commit') != '180ffad37821835be3338e66e27c755982a16468'
            or config.get('source_commit') != 'cdc022eee15fbf7404d4cb30cf2d0102d29e550c'
            or config.get('ancestor_commit') != '424e4d962803b5cc7a3667a7df4604fbd128733a'
            or config.get('workshop_manifest') != '1963361040482473746'
            or config.get('game_version') != 'Operation Postern v1.19.4.2.2da5 (0bdb)'
            or set(config.get('outputs', {})) != PATHS):
        raise ValueError('unreviewed capture-news source, host or output inventory')
    record = config['outputs'][EVENTS]
    if (record.get('classification') != 'ADD' or record.get('previous_snapshot') != 'compat_before/' + EVENTS
            or any(not re.fullmatch('[A-F0-9]{64}', record.get(key, ''))
                   for key in ('sha256', 'previous_sha256')) or record.get('size', 0) <= 0):
        raise ValueError('unreviewed capture-news output contract')
    return config


def frozen(relative: str, expected: str, size: int | None = None) -> bytes:
    path = (SNAPSHOT / relative).resolve()
    path.relative_to(SNAPSHOT.resolve())
    raw = path.read_bytes()
    if sha(raw) != expected or (size is not None and len(raw) != size):
        raise ValueError(f'capture-news frozen input drift: {relative}')
    return raw


@lru_cache(maxsize=1)
def manifest() -> dict:
    config = lock()
    result = json.loads(frozen('source-manifest.json', config['source_manifest_sha256']))
    if (result.get('source_commit') != config['source_commit']
            or result.get('ancestor_commit') != config['ancestor_commit']
            or result.get('compatibility_base_commit') != config['base_commit']
            or set(result.get('sources', {})) != {'donor_before', 'donor_after', 'compat_before', 'alignment_document'}):
        raise ValueError('capture-news source inventory drift')
    for record in result['sources'].values():
        frozen(record['snapshot'], record['sha256'], record['size'])
    expected_states = {608: 9843, 1114: 11913, 1116: 6999, 1035: None, 1037: None}
    if {row['state_id']: row['city_province'] for row in result['host_inputs'].values()} != expected_states:
        raise ValueError('capture-news host state inventory drift')
    host = Path(config['rt56_root']).resolve()
    for relative, record in result['host_inputs'].items():
        path = (host / relative).resolve()
        path.relative_to(host)
        raw = frozen(record['snapshot'], record['sha256'], record['size'])
        if path.read_bytes() != raw:
            raise ValueError(f'capture-news current RT56 input drift: {relative}')
        state = re.search(rb'(?m)^\s*id\s*=\s*(\d+)\b', raw)
        provinces = re.search(rb'\bprovinces\s*=\s*\{([^}]+)\}', raw)
        if state is None or int(state[1]) != record['state_id'] or provinces is None:
            raise ValueError(f'capture-news host state schema drift: {relative}')
        city = record['city_province']
        if city is not None and city not in {int(x) for x in re.findall(rb'\d+', provinces[1])}:
            raise ValueError(f'capture-news city parent drift: {relative}')
    game = result['game']
    raw = frozen(game['snapshot'], game['sha256'], game['size'])
    if (Path(game['original_path']).read_bytes() != raw
            or json.loads(raw.decode('utf-8-sig'))['version'] != config['game_version']):
        raise ValueError('capture-news installed game version drift')
    schema = result.get('schema_inputs', {})
    if set(schema) != {'documentation/triggers_documentation.md', 'common/national_focus/soviet.txt'}:
        raise ValueError('capture-news installed schema inventory drift')
    vanilla = Path(config['vanilla_root']).resolve()
    for relative, record in schema.items():
        path = (vanilla / relative).resolve()
        path.relative_to(vanilla)
        raw = path.read_bytes()
        if sha(raw) != record['sha256'] or len(raw) != record['size']:
            raise ValueError(f'capture-news installed schema source drift: {relative}')
    workshop = result['workshop']
    acf = Path(workshop['original_path']).read_text(encoding='utf-8-sig')
    entries = [dict(re.findall(r'"([^"\r\n]+)"\s*"([^"]*)"', body))
               for body in re.findall(r'"820260968"\s*\{([^}]+)\}', acf)]
    if (len(entries) != 2
            or any(entry.get('manifest', '').strip() != config['workshop_manifest'] for entry in entries)
            or entries[-1].get('latest_manifest', '').strip() != config['workshop_manifest']
            or workshop['manifest'] != config['workshop_manifest']):
        raise ValueError('capture-news installed RT56 Workshop manifest drift')
    return result


def previous_bytes() -> bytes:
    record = lock()['outputs'][EVENTS]
    return frozen(record['previous_snapshot'], record['previous_sha256'])


