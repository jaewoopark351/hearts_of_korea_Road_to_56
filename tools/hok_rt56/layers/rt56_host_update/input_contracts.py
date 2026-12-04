#20261203_kpopmodder: Preserve rt56_host_update input contracts in the legacy public namespace.
def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest().upper()


@lru_cache(maxsize=1)
def lock() -> dict:
    data = json.loads(LOCK_PATH.read_text(encoding='utf-8'))
    if (data['format'] != 1 or data['previous_manifest'] != '7553774178744855191'
            or data['workshop_manifest'] != '1963361040482473746'):
        raise ValueError('unreviewed RT56 host transition')
    return data


def frozen(relative: str) -> bytes:
    path = (SNAPSHOT / relative).resolve()
    path.relative_to(SNAPSHOT.resolve())
    data = path.read_bytes()
    if sha(data) != lock()['files'][relative]['sha256']:
        raise ValueError(f'host transition frozen input drift: {relative}')
    return data


