#20261203_kpopmodder: Preserve build_korean_assets aircraft models in the legacy public namespace.
def build_mesh_registry() -> bytes:
    text, bom, newline = normalized_source(HOK_ROOT / MESH_REGISTRY)
    for old, new in MESH_IDS.items():
        text = replace_count(
            text,
            f'name = "{old}"',
            f'name = "{new}"',
            1,
            f"HOK mesh ID {old}",
        )
    text = replace_count(
        text,
        "objectTypes = {\n",
        "objectTypes = {\n\t# Compatibility-local IDs keep HOK models without redefining RT56 KOR meshes.\n",
        1,
        "HOK plane registry header",
    )
    return encode_like(text, bom, newline)


def build_entity_registry(supply_state: str) -> bytes:
    text, bom, newline = normalized_source(HOK_ROOT / ENTITY_REGISTRY)
    for old, new in ENTITY_IDS.items():
        text = replace_count(
            text,
            f'name = "{old}"',
            f'name = "{new}"',
            1,
            f"HOK entity ID {old}",
        )
    for old, new in MESH_IDS.items():
        text = replace_count(
            text,
            f'pdxmesh = "{old}"',
            f'pdxmesh = "{new}"',
            1,
            f"HOK entity mesh reference {old}",
        )

    medium_start, medium_end = named_block_span(
        text, "entity", "hok_rt56_KOR_medium_plane_entity"
    )
    medium = text[medium_start:medium_end]
    bomb_start, bomb_end = named_block_span(medium, "state", "bomb")
    medium = medium[:bomb_end] + "\n" + supply_state + medium[bomb_end:]
    text = text[:medium_start] + medium + text[medium_end:]
    text = (
        "# HOK basic aircraft use compatibility-local IDs; the medium entity keeps "
        "RT56's current supply-drop state.\n\n"
        + text
    )
    return encode_like(text, bom, newline)


def build_graphic_db() -> bytes:
    text, bom, newline = normalized_source(HOK_ROOT / GRAPHIC_DB)
    for old, new, expected in (
        ("KOR_light_plane_entity", "hok_rt56_KOR_light_plane_entity", 2),
        ("KOR_medium_plane_entity", "hok_rt56_KOR_medium_plane_entity", 1),
        ("KOR_heavy_plane_entity", "hok_rt56_KOR_heavy_plane_entity", 1),
    ):
        text = replace_count(text, old, new, expected, f"HOK graphic model {old}")
    text = replace_count(
        text,
        "supersonic_fighter_equipment_1",
        "jet_fighter_equipment_x",
        1,
        "removed HOK supersonic equipment ID",
    )
    return encode_like(text, bom, newline)


