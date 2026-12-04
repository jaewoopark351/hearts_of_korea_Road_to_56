#20261203_kpopmodder: Preserve upstream_industry_update fission contracts in the legacy public namespace.
@lru_cache(maxsize=1)
def fission_lock() -> dict:
    config = json.loads(FISSION_LOCK_PATH.read_text(encoding='utf-8'))
    if (config.get('format') != 1 or config.get('revision') != '2026-11-11-fission-v1'
            or config.get('base_commit') != '6931151ff3009127bf35564cd39eb9b2df88f508'
            or config.get('source_commit') != '1c2e5423c08677228fa89c0181535bc30fc5764d'
            or config.get('path') != FOCUS
            or config.get('focus_id') != 'HOK_KOR_fission_chain_reaction_experiments'
            or config.get('checkout') != 'crlf'
            or config.get('previous_sha256') != lock()['outputs'][FOCUS]['sha256']
            or config.get('classification') != 'THREE_WAY_MERGE'):
        raise ValueError('unreviewed fission source, target or predecessor')
    command = ['git', '-C', config['donor_root']]
    blob = subprocess.check_output(command + ['rev-parse', config['source_commit'] + ':' + FOCUS]).decode().strip()
    source = subprocess.check_output(command + ['cat-file', 'blob', blob])
    anchor = ('\t\t\t\tname = HOK_KOR_fission_chain_reaction_experiments\r\n'
              '\t\t\t\tahead_reduction = 2\r\n')
    addition = ('\t\t\t\t#20261111_kpopmodder: Add a 150% research bonus while preserving the two-year ahead-of-time reduction.\r\n'
                '\t\t\t\tbonus = 1.5\r\n')
    if (blob != config['source_blob'] or sha(source) != config['source_object_sha256']
            or b'\r' in source or config['anchor'] != anchor or config['added_lines'] != addition):
        raise ValueError('fission immutable source or two-line delta drift')
    before = source.replace(b'\n', b'\r\n')
    if (sha(before) != config['source_before_sha256'] or before.count(anchor.encode()) != 1
            or sha(before.replace(anchor.encode(), (anchor + addition).encode(), 1)) != config['source_sha256']):
        raise ValueError('fission reviewed donor delta drift')
    for relative, expected in config['documents'].items():
        path = (FISSION_SNAPSHOT / relative).resolve()
        path.relative_to(FISSION_SNAPSHOT.resolve())
        if sha(path.read_bytes()) != expected:
            raise ValueError(f'fission source-document drift: {relative}')
    for relative, record in config['host_inputs'].items():
        path = Path(lock()[record['provider'] + '_root']) / relative
        if sha(path.read_bytes()) != record['sha256']:
            raise ValueError(f'fission host/schema drift: {relative}')
    return config


@lru_cache(maxsize=1)
def current_outputs() -> dict[str, bytes]:
    outputs = dict(build_outputs())
    config = fission_lock()
    before = outputs[FOCUS]
    anchor, addition = config['anchor'].encode(), config['added_lines'].encode()
    start, end = reward(before.decode('utf-8'), config['focus_id'])
    if (sha(before) != config['previous_sha256'] or before.count(anchor) != 1
            or anchor.decode() not in before.decode('utf-8')[start:end]):
        raise ValueError('fission bonus is outside the reviewed focus reward')
    after = before.replace(anchor, anchor + addition, 1)
    if sha(after) != config['sha256'] or len(after) != config['size']:
        raise ValueError('fission final-output drift')
    outputs[FOCUS] = after
    return outputs


def fission_historical(relative: str | Path, data: bytes) -> bytes:
    if canonical_name(relative) == FOCUS and sha(data) == fission_lock()['sha256']:
        if data != current_outputs()[FOCUS]:
            raise ValueError('fission final-output proof failed')
        return build_outputs()[FOCUS]
    return data


