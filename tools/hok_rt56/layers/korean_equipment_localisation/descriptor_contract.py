#20261203_kpopmodder: Preserve korean_equipment_localisation descriptor contract in the legacy public namespace.
@lru_cache(maxsize=1)
def descriptor_before() -> bytes:
    config = lock()
    record = config['descriptor_input']
    command = ['git', '-C', str(config['roots']['compat'])]
    blob = subprocess.check_output(command + ['rev-parse', record['commit'] + ':' + DESCRIPTOR]).decode().strip()
    raw = subprocess.check_output(command + ['cat-file', 'blob', record['blob']])
    if (blob != record['blob'] or sha(raw) != record['object_sha256'] or len(raw) != record['object_size']
            or sha(raw) != record['before_sha256'] or len(raw) != record['before_size'] or b'\r' in raw):
        raise ValueError('equipment descriptor immutable input drift')
    return raw


def descriptor_bytes() -> bytes:
    before = descriptor_before()
    anchor = b'\t"Korean Language"\n'
    addition = ('\t' + DESCRIPTOR_NOTE + '\n\t"' + RTK_DEPENDENCY + '"\n').encode('utf-8')
    if before.count(anchor) != 1 or RTK_DEPENDENCY.encode() in before:
        raise ValueError('equipment descriptor dependency anchor drift')
    data = before.replace(anchor, anchor + addition, 1)
    record = lock()['outputs'][DESCRIPTOR]
    if sha(data) != record['sha256'] or len(data) != record['size'] or record['classification'] != 'OVERRIDE':
        raise ValueError('equipment descriptor registered output drift')
    return data


def descriptor_historical_bytes(relative: str | Path, data: bytes) -> bytes:
    """Reverse only the exact generated descriptor; leave every unknown payload raw."""
    if str(relative).replace('\\', '/').casefold() != DESCRIPTOR:
        return data
    return descriptor_before() if data == descriptor_bytes() else data


