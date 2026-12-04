#20261203_kpopmodder: Preserve upstream_cndp owner additions in the legacy public namespace.
def cndp_additions(donor_root: Path) -> dict[str, bytes]:
    """Return 17 source-derived new paths; write nothing and preserve DDS bytes."""
    trigger = _read(donor_root, TRIGGERS).decode("utf-8")
    for region in REGIONS:
        _one(trigger, "HOK_KOR_cndp_" + region + "_territory_trigger")
    additions = {TRIGGERS: _map_geography(trigger).encode("utf-8"), GFX: _read(donor_root, GFX)}
    for region in REGIONS:
        relative = f"gfx/interface/decisions/HOK_KOR/cndp/cndp_{region}.dds"
        data = _read(donor_root, relative)
        if len(data) != 4224 or data[:4] != b"DDS " or struct.unpack_from("<II", data, 12) != (32, 32):
            raise ValueError(f"unexpected CNDP DDS dimensions/length: {relative}")
        additions[relative] = data
    for language in ("english", "korean"):
        relative = f"localisation/{language}/HOK_KOR_cndp_state_development_l_{language}.yml"
        additions[relative] = _localisation(donor_root, language)
    return additions
