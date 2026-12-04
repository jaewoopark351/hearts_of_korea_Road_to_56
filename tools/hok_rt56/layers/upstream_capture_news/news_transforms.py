#20261203_kpopmodder: Preserve upstream_capture_news news transforms in the legacy public namespace.
def generated_bytes() -> bytes:
    records = manifest()['sources']
    before = frozen(records['donor_before']['snapshot'], records['donor_before']['sha256']).replace(b'\r\n', b'\n')
    after = frozen(records['donor_after']['snapshot'], records['donor_after']['sha256']).replace(b'\r\n', b'\n')
    proof, result = before, previous_bytes()
    for identifier in IDS:
        start, end = trigger_span(before, identifier)
        old = before[start:end]
        start, end = trigger_span(after, identifier, note=True)
        updated = after[start:end]
        if proof.count(old) != 1: raise ValueError(f'ambiguous donor trigger: {identifier}')
        proof = proof.replace(old, updated, 1)
        #20261112_kpopmodder: Retain the donor city/war pairs while using RT56 Nanjing1114 and Chongqing1116.
        if identifier == 'newsk.23':
            if updated.count(b'1035 = { is_owned_by = CHI }') != 1: raise ValueError('Nanjing source parent drift')
            updated = updated.replace(b'1035 = { is_owned_by = CHI }', b'1114 = { is_owned_by = CHI }')
        elif identifier == 'newsk.24':
            if updated.count(b'1037 = { is_owned_by = ') != 2: raise ValueError('Chongqing source parent drift')
            updated = updated.replace(b'1037 = { is_owned_by = ', b'1116 = { is_owned_by = ')
        start, end = trigger_span(result, identifier)
        current = result[start:end]
        if current.replace(b'\r\n', b'\n') != old:
            raise ValueError(f'unreviewed compatibility trigger predecessor: {identifier}')
        newline = b'\r\n' if b'\r\n' in current else b'\n'
        result = result[:start] + updated.replace(b'\n', newline) + result[end:]
    if proof != after: raise ValueError('donor capture-news delta extends beyond three reviewed triggers')
    if any(re.search(rb'(?m)^\s*id\s*=\s*' + re.escape(identifier) + rb'\s*$', result)
           for identifier in (b'newsk.27', b'newsj.1', b'newsj.2', b'newsj.3', b'newsj.4')):
        raise ValueError('capture-news update restored pruned content')
    return result


