#20261203_kpopmodder: Preserve korean_state_split geographic editing in the legacy public namespace.
def remap(data: bytes) -> bytes:
    mapping=state_mapping()
    return _NUMBER.sub(lambda m:str(mapping[int(m[0])]).encode() if int(m[0]) in mapping else m[0],data)

def _map_building_row(row: bytes) -> bytes:
    fields=row.split(b';')
    if len(fields)!=7: raise ValueError(f'malformed donor display row: {row!r}')
    state=int(fields[0]);fields[0]=str(state_mapping().get(state,state)).encode()
    linked=int(fields[6])
    if linked in PROVINCES:fields[6]=str(PROVINCES[linked]).encode()
    return b';'.join(fields)

