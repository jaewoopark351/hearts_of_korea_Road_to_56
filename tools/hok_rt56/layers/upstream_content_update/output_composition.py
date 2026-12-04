#20261203_kpopmodder: Preserve upstream_content_update output composition in the legacy public namespace.
def preview_outputs() -> dict[str,bytes]:
    """Build from immutable ancestors, never from the mutable runtime tree."""
    verify_inputs()
    from upstream_cndp import apply_cndp,cndp_additions
    from upstream_civic_display import apply_civic_display,civic_additions
    from upstream_state_references import apply_references,reference_additions
    donor = SNAPSHOT/'runtime'
    result = {}
    for relative, record in lock()['inputs'].items():
        before = frozen(record['snapshot_path'],record['sha256'])
        data = apply_references(relative,before,donor)
        data = apply_civic_display(relative,data,donor)
        data = apply_cndp(relative,data,donor)
        if data != before:
            result[relative] = data
    for additions in (reference_additions(donor),civic_additions(donor),cndp_additions(donor)):
        for relative,data in additions.items():
            if relative in result and result[relative] != data:
                raise ValueError(f'November duplicate generator ownership: {relative}')
            result[relative] = data
    return result

@lru_cache(maxsize=1)
def build_outputs() -> dict[str,bytes]:
    result = preview_outputs()
    records = lock()['outputs']
    if set(result) != set(records):
        raise ValueError('November runtime output allowlist drift')
    for relative,data in result.items():
        if sha(data) != records[relative]['sha256']:
            raise ValueError(f'November reviewed output drift: {relative}')
    return result

