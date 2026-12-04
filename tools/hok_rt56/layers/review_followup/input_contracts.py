#20261203_kpopmodder: Preserve review_followup input contracts in the legacy public namespace.
def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest().upper()


#20261109_kpopmodder: Treat Windows case aliases as the same protected relative output in every entry point.
def canonical_name(relative: str | Path) -> str:
    name = str(relative).replace('\\', '/')
    return next((path for path in PATHS if path.casefold() == name.casefold()), name)


@lru_cache(maxsize=1)
def lock() -> dict:
    result = json.loads(LOCK_PATH.read_text(encoding='utf-8'))
    if (result.get('format') != 1 or result.get('revision') != '2026-11-09-review-followup-v1'
            or result.get('base_commit') != 'f8fdd821cf80dd291b02a59b55e8d85fe558a9b3'
            or set(result.get('outputs', {})) != PATHS):
        raise ValueError('unreviewed follow-up revision or output inventory')
    return result


def previous_bytes(relative: str) -> bytes:
    record = lock()['outputs'][relative]
    path = (SNAPSHOT / record['previous_snapshot']).resolve()
    path.relative_to(SNAPSHOT.resolve())
    if record['previous_snapshot'] != 'before/' + relative:
        raise ValueError('follow-up ancestor path drift')
    data = path.read_bytes()
    if sha(data) != record['previous_sha256']:
        raise ValueError(f'follow-up frozen ancestor drift: {relative}')
    return data


def verify_inputs() -> None:
    for relative in PATHS:
        previous_bytes(relative)
    config = lock()
    host = Path(config['rt56_root'])
    acf = (host.parents[2] / 'appworkshop_394360.acf').read_text(encoding='utf-8-sig')
    entries = re.findall(r'"820260968"\s*\{([^{}]+)\}', acf)
    manifests = [m for entry in entries for m in re.findall(r'"(?:latest_)?manifest"\s*"(\d+)"', entry)]
    if len(manifests) < 2 or any(value != config['workshop_manifest'] for value in manifests):
        raise ValueError('follow-up RT56 installed/latest manifest drift')
    game = json.loads((Path(config['vanilla_root']) / 'launcher-settings.json').read_text(encoding='utf-8-sig'))
    if game['version'] != config['game_version']:
        raise ValueError('follow-up installed game-version drift')


