#20261203_kpopmodder: Preserve build_rt56_map output composition in the legacy public namespace.
def build_all(*, buildings_only: bool = False) -> tuple[dict[str, bytes], Counter[int], int]:
    definition = build_definition()
    provinces, pixel_counts, overlay_pixels = build_provinces_bmp()
    state_outputs = build_states()
    if buildings_only:
        railway = (REPO_ROOT / "map/railways.txt").read_bytes()
        if sha256_bytes(railway) != BUILDINGS_ONLY_RAILWAY_SHA256:
            raise BuildError("buildings-only mode requires the unchanged audited railway output")
    else:
        railway = build_railways()
    outputs = {
        "map/definition.csv": definition,
        "map/provinces.bmp": provinces,
        "map/buildings.txt": build_buildings(provinces, definition, state_outputs),
        "map/railways.txt": railway,
        "map/supply_nodes.txt": build_supply_nodes(),
        "map/unitstacks.txt": build_unitstacks(),
        "map/strategicregions/186-Korea.txt": build_strategic_region(),
        **state_outputs,
    }
    validate_effective_states(state_outputs, definition)
    validate_map_references(outputs)
    if buildings_only:
        companions = {path: data for path, data in outputs.items() if path != "map/buildings.txt"}
        #20261107_kpopmodder: Audit unchanged historical companions through the exact verified split reversal.
        from korean_state_split import historical_bytes
        mismatches = [path for path, data in companions.items() if not (REPO_ROOT / path).is_file() or historical_bytes(path, (REPO_ROOT / path).read_bytes()) != data]
        if len(companions) != 17 or mismatches:
            raise BuildError(f"buildings-only mode requires 17 unchanged map companions: {mismatches}")
    #20261107_kpopmodder: Preserve the reviewed split as the final layer over historical map synthesis.
    from korean_state_split import finalize_outputs
    outputs = finalize_outputs(outputs, owner="map")
    if buildings_only:
        #20261108_kpopmodder: Require the complete final map before limiting placement-only writes.
        companions = {path: data for path, data in outputs.items() if path != "map/buildings.txt"}
        mismatches = [path for path, data in companions.items() if not (REPO_ROOT / path).is_file() or (REPO_ROOT / path).read_bytes() != data]
        if len(companions) != 23 or mismatches:
            raise BuildError(f"buildings-only mode requires 23 unchanged final map companions: {mismatches}")
        outputs = {"map/buildings.txt": outputs["map/buildings.txt"]}
    return outputs, pixel_counts, overlay_pixels


