#20261203_kpopmodder: Preserve upstream_commanders character transforms in the legacy public namespace.
def character_delta(data: bytes, before: bytes, after: bytes) -> tuple[bytes, bytes]:
    proof = before
    for identifier in IDS:
        start, end = named_block(before, identifier)
        old = before[start:end]
        start, end = named_block(after, identifier)
        new = after[start:end]
        proof = replace_once(proof, old, new, identifier + '/donor')
        start, end = named_block(data, identifier)
        current = data[start:end]
        if current.replace(b'\r\n', b'\n') != old:
            raise ValueError(f'unreviewed commander character predecessor: {identifier}')
        newline = b'\r\n' if b'\r\n' in current else b'\n'
        data = data[:start] + new.replace(b'\n', newline) + data[end:]
    return data, proof


