#20261203_kpopmodder: Preserve build_korean_assets output composition in the legacy public namespace.
def build_outputs() -> dict[Path, bytes]:
    verify_sources()
    supply_state = verify_rt56_id_contract()
    verify_namespaces_unoccupied()
    outputs = {
        MERGED_VOICE_REGISTRY: build_voice_registry(),
        MESH_REGISTRY: build_mesh_registry(),
        ENTITY_REGISTRY: build_entity_registry(supply_state),
        GRAPHIC_DB: build_graphic_db(),
    }
    outputs.update({path: (HOK_ROOT / path).read_bytes() for path in VOICE_WAV_HASHES})
    outputs.update({path: (HOK_ROOT / path).read_bytes() for path in PLANE_PAYLOAD_HASHES})
    verify_voice_output(outputs[MERGED_VOICE_REGISTRY])
    verify_plane_outputs(outputs)
    return outputs


