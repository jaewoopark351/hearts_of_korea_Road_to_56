#20261203_kpopmodder: Preserve upstream_democratic_support target regions in the legacy public namespace.
def region_ids() -> list[int]:
    raw = MAPPING_PATH.read_bytes()
    if sha(raw) != lock()['mapping_sha256']: raise ValueError('democratic geographic mapping drift')
    mapping = json.loads(raw)
    ids = mapping['mainland_state_ids']
    if (len(ids) != mapping['mainland_state_count'] or ids != sorted(set(ids))
            or mapping['seed_state_ids'] != [597, 743]
            or mapping.get('unresolved_geographic_mappings') != []):
        raise ValueError('democratic geographic coverage remains unresolved')
    return ids


