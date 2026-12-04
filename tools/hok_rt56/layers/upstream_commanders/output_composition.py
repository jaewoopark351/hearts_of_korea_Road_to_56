#20261203_kpopmodder: Preserve upstream_commanders output composition in the legacy public namespace.
def preview_outputs() -> dict[str, bytes]:
    records = manifest()['sources']
    result = {}
    for name in sorted(PATHS):
        pair = {stage:frozen(record['snapshot'], record['sha256'], record['size']).replace(b'\r\n', b'\n')
                for stage,record in records[name].items()}
        before, after = pair['before'], pair['after']
        current = previous_bytes(name)
        if name == CHARACTERS:
            output, proof = character_delta(current, before, after)
        elif name == FOCUS:
            output, proof = focus_delta(current), focus_delta(before)
        elif name == HISTORY:
            output, proof = history_delta(current), history_delta(before)
        else:
            output = locale_delta(current, english=name == ENGLISH)
            # Both donor channels contain Korean; translate only the actual English output.
            proof = locale_delta(before.replace(b'l_english:', b'l_korean:'))
            if name == ENGLISH: proof = proof.replace(b'l_korean:', b'l_english:')
        if proof != after: raise ValueError(f'donor commander delta extends beyond reviewed hunks: {name}')
        result[name] = output
    return result


@lru_cache(maxsize=1)
def build_outputs() -> dict[str, bytes]:
    result = preview_outputs()
    for name, data in result.items():
        record = lock()['outputs'][name]
        if sha(data) != record['sha256'] or len(data) != record['size']:
            raise ValueError(f'commander generated output drift: {name}')
    return result


