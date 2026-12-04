#20261203_kpopmodder: Preserve review_followup output composition in the legacy public namespace.
@lru_cache(maxsize=1)
def build_outputs() -> dict[str, bytes]:
    from review_followup_content import apply_civic_numeric
    from review_followup_map import apply_map
    verify_inputs()
    result = {}
    for relative, record in lock()['outputs'].items():
        before = previous_bytes(relative)
        after = apply_map(relative, apply_civic_numeric(relative, before))
        if sha(after) != record['sha256']:
            raise ValueError(f'unreviewed follow-up generated output: {relative}')
        result[relative] = after
    return result


