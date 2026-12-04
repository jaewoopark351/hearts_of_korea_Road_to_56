#20261203_kpopmodder: Preserve review_followup historical view in the legacy public namespace.
def historical_bytes(relative: str | Path, data: bytes) -> bytes:
    """Reverse only the registered final bytes; unrelated/unknown bytes stay raw."""
    #20261114_kpopmodder: Prove the exact commander delta before enforcing every unchanged historical pin.
    from upstream_commanders import historical_bytes as commander_historical
    data = commander_historical(relative, data)
    #20261112_kpopmodder: Prove the Korean recruitment portraits and name exclusions before checking their historical inputs.
    from upstream_scientists import historical_bytes as scientist_historical
    data = scientist_historical(relative, data)
    #20261112_kpopmodder: Prove the city-news revision before checking unchanged historical output contracts.
    from upstream_capture_news import historical_bytes as capture_historical
    data = capture_historical(relative, data)
    #20261110_kpopmodder: Preserve old descriptor pins only after proving the exact dependency-edge output.
    from korean_equipment_localisation import descriptor_historical_bytes
    data = descriptor_historical_bytes(relative, data)
    #20261110_kpopmodder: Prove and reverse the later industry revision before checking unchanged repair ancestry.
    from upstream_industry_update import historical_bytes as industry_historical
    data = industry_historical(relative, data)
    #20261109_kpopmodder: Prove the later English terminology revision before enforcing this unchanged repair contract.
    from english_terminology import historical_bytes as terminology_historical
    data = terminology_historical(relative, data)
    name = canonical_name(relative)
    if not LOCK_PATH.is_file() or name not in PATHS:
        return data
    record = lock()['outputs'][name]
    if sha(data) == record['sha256']:
        if data != build_outputs()[name]:
            raise ValueError(f'follow-up final-output proof failed: {name}')
        return previous_bytes(name)
    return data


