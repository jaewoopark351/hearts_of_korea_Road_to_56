#20261203_kpopmodder: Preserve upstream_commanders input contracts in the legacy public namespace.
def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest().upper()


def canonical_name(relative: str | Path) -> str:
    path = (ROOT / Path(str(relative).replace('\\', '/'))).resolve()
    name = path.relative_to(ROOT.resolve()).as_posix()
    return next((p for p in PATHS if p.casefold() == name.casefold()), name)


@lru_cache(maxsize=1)
def lock() -> dict:
    config = json.loads(LOCK_PATH.read_text(encoding='utf-8'))
    if (config.get('format') != 1 or config.get('revision') != '2026-11-14-commander-unlock-v1'
            or config.get('base_commit') != 'b5308a027385cc021243a443ff49b728707e081e'
            or config.get('source_commit') != '0c19f58fa7a9ff898196dcdbe46edfd0ad5fdbbc'
            or config.get('ancestor_commit') != '065b5550448d6415901456503ef28b27f4530cc1'
            or config.get('workshop_manifest') != '1963361040482473746'
            or config.get('game_version') != 'Operation Postern v1.19.5.0.7c6c (c184)'
            or set(config.get('outputs', {})) != PATHS):
        raise ValueError('unreviewed commander source, host or output inventory')
    for name, record in config['outputs'].items():
        if (record.get('previous_snapshot') != 'compat_before/' + name
                or record.get('classification') != ({CHARACTERS:'THREE_WAY_MERGE', FOCUS:'THREE_WAY_MERGE',
                    HISTORY:'OVERRIDE', ENGLISH:'ADD', KOREAN:'ADD'}[name])
                or any(not re.fullmatch('[A-F0-9]{64}', record.get(k, '')) for k in ('sha256', 'previous_sha256'))):
            raise ValueError(f'unreviewed commander output contract: {name}')
    return config


def frozen(relative: str, expected: str, size: int | None = None) -> bytes:
    path = (SNAPSHOT / relative).resolve()
    path.relative_to(SNAPSHOT.resolve())
    data = path.read_bytes()
    if sha(data) != expected or (size is not None and len(data) != size):
        raise ValueError(f'commander frozen input drift: {relative}')
    return data


@lru_cache(maxsize=1)
def manifest() -> dict:
    config = lock()
    result = json.loads(frozen('source-manifest.json', config['source_manifest_sha256']))
    if (result.get('source_commit') != config['source_commit']
            or result.get('ancestor_commit') != config['ancestor_commit']
            or result.get('compatibility_base_commit') != config['base_commit']
            or set(result.get('sources', {})) != PATHS
            or set(result.get('predecessors', {})) != PATHS
            or set(result.get('documents', {})) != {'docs/HOK_KOREAN_COMMANDER_UNLOCK_TRANSFER_PLAN.md',
                'docs/HOK_KOREAN_SECOND_WAVE_PLAN.md', 'docs/incidents/2026-11-14-korean-commander-unlock-transfer.md'}):
        raise ValueError('commander source manifest inventory drift')
    for name, records in result['sources'].items():
        if set(records) != {'before', 'after'}: raise ValueError(f'commander source pair drift: {name}')
        for stage, record in records.items():
            if record['snapshot'] != ('before/' if stage == 'before' else 'runtime/') + name:
                raise ValueError(f'commander source path drift: {name}')
            frozen(record['snapshot'], record['sha256'], record['size'])
    for name, record in result['predecessors'].items():
        expected = config['outputs'][name]
        if record['snapshot'] != expected['previous_snapshot'] or record['sha256'] != expected['previous_sha256']:
            raise ValueError(f'commander predecessor contract drift: {name}')
        frozen(record['snapshot'], record['sha256'], record['size'])
    for record in result['documents'].values(): frozen(record['snapshot'], record['sha256'], record['size'])
    roots = {'RT56':Path(config['rt56_root']), 'VANILLA':Path(config['vanilla_root'])}
    if set(result.get('references', {})) != {
            'RT56/descriptor.mod', 'RT56/common/characters/KOR.txt', 'RT56/common/national_focus/korea.txt',
            'VANILLA/launcher-settings.json', 'VANILLA/documentation/triggers_documentation.md',
            'VANILLA/documentation/effects_documentation.md', 'VANILLA/common/characters/BEL.txt',
            'VANILLA/common/characters/SPR.txt', 'VANILLA/common/national_focus/belgium.txt'}:
        raise ValueError('commander host/schema reference inventory drift')
    for name, record in result['references'].items():
        provider, relative = name.split('/', 1)
        root = roots[provider].resolve()
        path = (root / relative).resolve()
        path.relative_to(root)
        raw = path.read_bytes()
        if (str(path) != record['original_path'] or sha(raw) != record['sha256'] or len(raw) != record['size']):
            raise ValueError(f'commander installed reference drift: {name}')
    game = json.loads((roots['VANILLA'] / 'launcher-settings.json').read_text(encoding='utf-8-sig'))
    if game['version'] != config['game_version']: raise ValueError('commander installed game version drift')
    acf = (roots['RT56'].parents[2] / 'appworkshop_394360.acf').read_text(encoding='utf-8-sig')
    entries = [dict(re.findall(r'"([^"\r\n]+)"\s*"([^"]*)"', body))
               for body in re.findall(r'"820260968"\s*\{([^}]+)\}', acf)]
    if (len(entries) != 2 or any(e.get('manifest') != config['workshop_manifest'] for e in entries)
            or entries[-1].get('latest_manifest') != config['workshop_manifest']):
        raise ValueError('commander installed/latest RT56 Workshop manifest drift')
    return result


def previous_bytes(relative: str) -> bytes:
    record = lock()['outputs'][relative]
    return frozen(record['previous_snapshot'], record['previous_sha256'])


