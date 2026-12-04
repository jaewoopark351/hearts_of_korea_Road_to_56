#20261203_kpopmodder: Preserve upstream_content_update input contracts in the legacy public namespace.
def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest().upper()

@lru_cache(maxsize=1)
def lock() -> dict:
    data = json.loads(LOCK_PATH.read_text(encoding='utf-8'))
    if data['format'] != 1 or data['source_commit'] != '596b221bb994d93fce552d3ee1ba70fa9b5640f1':
        raise ValueError('unreviewed November content source')
    return data

def frozen(relative: str, expected: str | None = None) -> bytes:
    path = (SNAPSHOT / relative).resolve()
    path.relative_to(SNAPSHOT.resolve())
    data = path.read_bytes()
    if expected is not None and sha(data) != expected:
        raise ValueError(f'November frozen input drift: {relative}')
    return data

def verify_inputs() -> None:
    config = lock()
    manifest = json.loads(frozen('source-manifest.json',config['source_manifest_sha256']))
    for group in ('runtime','documents'):
        for relative, record in manifest[group].items():
            frozen(f'{group}/{relative}',record['sha256'])
    for relative, record in config['inputs'].items():
        frozen(record['snapshot_path'],record['sha256'])
    for relative, record in config.get('host_inputs',{}).items():
        source = (RT56 if record['provider']=='RT56' else VANILLA) / relative
        actual=sha(source.read_bytes())
        if actual != record['sha256']:
            from rt56_host_update import approved_input_transition
            if not approved_input_transition(record['provider'],relative,record['sha256'],actual):
                raise ValueError(f'November physical host/schema drift: {record["provider"]}/{relative}')
    acf = (RT56.parents[2]/'appworkshop_394360.acf').read_text(encoding='utf-8')
    entries = re.findall(r'"820260968"\s*\{([^{}]+)\}',acf)
    manifests = [m for entry in entries for m in re.findall(r'"(?:latest_)?manifest"\s*"(\d+)"',entry)]
    if len(manifests)<2 or any(m!=config['workshop_manifest'] for m in manifests):
        from rt56_host_update import approved_manifest_transition
        if not approved_manifest_transition(config['workshop_manifest'],manifests):
            raise ValueError('November RT56 installed/latest manifest drift')

