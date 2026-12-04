#20261203_kpopmodder: Preserve korean_state_split historical view in the legacy public namespace.
def historical_bytes(relative: str | Path, data: bytes) -> bytes:
    """Undo only a hash-verified final update for independent older contracts."""
    #20261205_kpopmodder: Prove the exact December history/callback delta before tracing the unchanged split ancestry.
    from upstream_december_update import historical_bytes as december_historical
    data=december_historical(relative,data)
    #20261109_kpopmodder: Reverse only the registered review repair before unchanged split/content/host ancestry.
    from review_followup import historical_bytes as review_historical
    data=review_historical(relative,data)
    #20261108_kpopmodder: Reverse the separately reviewed Steam host layer before older content contracts.
    from rt56_host_update import historical_bytes as host_historical
    data=host_historical(relative,data)
    #20261108_kpopmodder: Verify and reverse the exact subsequent content layer before the unchanged split contract.
    from upstream_content_update import historical_bytes as content_historical
    data=content_historical(relative,data)
    name=Path(relative).as_posix()
    if not LOCK_PATH.exists(): return data
    record=lock().get('outputs',{}).get(name)
    if not record or not record.get('previous_sha256'): return data
    if sha(data)==record['sha256']:
        result=compat_before(name)
        if sha(result)!=record['previous_sha256']: raise ValueError(f'bad historical split reversal: {name}')
        return result
    return data

