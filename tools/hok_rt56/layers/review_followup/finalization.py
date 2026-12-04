#20261203_kpopmodder: Preserve review_followup finalization in the legacy public namespace.
def finalize_one(relative: str | Path, data: bytes) -> bytes:
    #20261114_kpopmodder: Restore the verified predecessor for older owners and reapply commander unlocks last.
    from upstream_commanders import finalize_one as commander_finalize, historical_bytes as commander_historical
    data = commander_historical(relative, data)
    #20261112_kpopmodder: Keep the reviewed Korean recruitment portraits and name exclusions terminal for inherited writers.
    from upstream_scientists import finalize_one as scientist_finalize, historical_bytes as scientist_historical
    data = scientist_historical(relative, data)
    #20261112_kpopmodder: Keep the reviewed city-news triggers after every inherited output owner.
    from upstream_capture_news import finalize_one as capture_finalize
    #20261110_kpopmodder: Retain the exact terminal industry revision across every inherited output owner.
    from upstream_industry_update import finalize_one as industry_finalize, historical_bytes as industry_historical
    data = industry_historical(relative, data)
    #20261109_kpopmodder: Keep the independent English terminology revision terminal for every existing output owner.
    from english_terminology import finalize_one as terminology_finalize, historical_bytes as terminology_historical
    data = terminology_historical(relative, data)
    name = canonical_name(relative)
    if not LOCK_PATH.is_file() or name not in PATHS:
        return commander_finalize(relative, scientist_finalize(relative, capture_finalize(relative, industry_finalize(relative, terminology_finalize(relative, data)))))
    record = lock()['outputs'][name]
    if sha(data) not in (record['previous_sha256'], record['sha256']):
        raise ValueError(f'unreviewed follow-up predecessor: {name}')
    return commander_finalize(relative, scientist_finalize(relative, capture_finalize(relative, industry_finalize(relative, terminology_finalize(relative, build_outputs()[name])))))


def finalize_outputs(outputs: dict) -> dict:
    return {relative: finalize_one(relative, data) for relative, data in outputs.items()}


