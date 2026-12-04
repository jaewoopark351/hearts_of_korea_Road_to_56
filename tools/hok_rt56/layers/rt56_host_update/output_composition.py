#20261203_kpopmodder: Preserve rt56_host_update output composition in the legacy public namespace.
def preview_outputs() -> dict[str, bytes]:
    from korean_state_split_shared import rebase_updated_host
    from korean_state_split import OLD_STATES, NEW_STATES
    result = {}
    for name, record in lock()['outputs'].items():
        host = frozen(record['host_snapshot'])
        if name == BOOKMARK:
            result[name] = bookmark_output(host, frozen(record['previous_snapshot']))
        elif name == MIO:
            result[name] = mio_output(host)
        else:
            result[name] = rebase_updated_host(name, host, OLD_STATES | NEW_STATES)
    return result


@lru_cache(maxsize=1)
def build_outputs() -> dict[str, bytes]:
    if set(lock()['outputs']) != PATHS:
        raise ValueError('host transition output allowlist drift')
    result = preview_outputs()
    for name, data in result.items():
        if sha(data) != lock()['outputs'][name]['sha256']:
            raise ValueError(f'host transition generated output drift: {name}')
    return result


