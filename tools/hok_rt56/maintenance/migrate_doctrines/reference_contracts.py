#20261203_kpopmodder: Preserve migrate_doctrines reference contracts in the legacy public namespace.
def top_level_ids(path: Path) -> set[str]:
    text, _, _ = normalized_source(path)
    return set(re.findall(r"(?m)^([A-Za-z0-9_]+)[ \t]*=[ \t]*\{", text))


def active_block_ids(path: Path) -> set[str]:
    """Return uncommented block-assignment IDs at any indentation depth."""
    text, _, _ = normalized_source(path)
    return set(
        re.findall(r"(?m)^[ \t]*([A-Za-z0-9_]+)[ \t]*=[ \t]*\{", text)
    )


def verify_reference_contract() -> None:
    vanilla_ger, _, _ = normalized_source(
        VANILLA_ROOT / "history/countries/GER - Germany.txt"
    )
    rt56_ger, _, _ = normalized_source(
        RT56_ROOT / "history/countries/GER - Germany.txt"
    )
    if MOBILE_ROOTS not in vanilla_ger or MOBILE_1939_PROGRESS not in vanilla_ger:
        raise ValueError("vanilla GER doctrine migration example changed")
    if MOBILE_ROOTS not in rt56_ger:
        raise ValueError("RT56 GER grand-doctrine example changed")

    grand_sources = {
        "superior_firepower": VANILLA_ROOT / "common/doctrines/grand_doctrines/land_grand_doctrines.txt",
        "new_mobile_warfare": VANILLA_ROOT / "common/doctrines/grand_doctrines/land_grand_doctrines.txt",
        "new_convoy_raiding": VANILLA_ROOT / "common/doctrines/grand_doctrines/sea_grand_doctrines.txt",
        "new_battlefield_support": VANILLA_ROOT / "common/doctrines/grand_doctrines/air_grand_doctrines.txt",
    }
    sub_sources = {
        "mobile_infantry": RT56_ROOT / "common/doctrines/subdoctrines/land/infantry_subdoctrines.txt",
        "mission_type_tactics": RT56_ROOT / "common/doctrines/subdoctrines/land/operations_subdoctrines.txt",
        "mobile_recon_and_assault": RT56_ROOT / "common/doctrines/subdoctrines/land/combat_support_subdoctrines.txt",
        "air_subdoctrine_tactical_flexibility": VANILLA_ROOT / "common/doctrines/subdoctrines/air/air_fighter_aircraft_subdoctrines.txt",
        "air_subdoctrine_dive_bombers": VANILLA_ROOT / "common/doctrines/subdoctrines/air/air_strike_aircraft_subdoctrines.txt",
    }
    for identifier, path in {**grand_sources, **sub_sources}.items():
        if identifier not in top_level_ids(path):
            raise ValueError(f"doctrine ID {identifier!r} missing from {path}")

    for identifier, path in {
        "bba_early_transport_plane": RT56_ROOT / "common/technologies/bba_air_techs.txt",
        "early_transport_plane": RT56_ROOT / "common/technologies/air_techs.txt",
    }.items():
        if identifier in active_block_ids(path):
            raise ValueError(f"retired transport technology {identifier!r} is active in {path}")

    equipment_path = RT56_ROOT / "common/units/equipment/quad_engine_airframe.txt"
    equipment_text, _, _ = normalized_source(equipment_path)
    match = re.search(
        r"(?m)^[ \t]*transport_plane_equipment_1[ \t]*=[ \t]*\{",
        equipment_text,
    )
    if not match:
        raise ValueError(f"transport_plane_equipment_1 missing from {equipment_path}")
    opening = equipment_text.find("{", match.start(), match.end())
    block = equipment_text[match.start():matching_brace(equipment_text, opening)]
    if not re.search(r"(?m)^[ \t]*active[ \t]*=[ \t]*yes(?:[ \t]*#.*)?$", block):
        raise ValueError("RT56 transport_plane_equipment_1 is no longer globally active")


