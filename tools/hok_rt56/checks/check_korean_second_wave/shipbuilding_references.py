#20261203_kpopmodder: Preserve check_korean_second_wave shipbuilding references in the legacy public namespace.
def check_shipbuilding_references() -> None:
    check_new_id_collisions({
        "idea": ({SHIPBUILDING_SPIRIT}, "common/ideas"),
        "decision": ({SHIPBUILDING_DECISION}, "common/decisions"),
    }, {SHIPBUILDING_NEW_IDEAS, SHIPBUILDING_DECISIONS})
    equipment_files = {path.name: path for path in effective_files("common/units/equipment")}
    for archetype in SHIPBUILDING_ARCHETYPES:
        filename = {"support_ship_hull": "support_ships.txt", "repair_ship_hull": "repair_ships.txt",
                    "convoy": "convoys.txt"}.get(archetype, archetype + ".txt")
        require(filename in equipment_files, f"shipbuilding equipment source missing: {filename}")
        definitions = named(one(read(equipment_files[filename]), "equipments"))
        require(archetype in definitions and scalar(definitions[archetype], "is_archetype") == "yes",
                f"shipbuilding archetype missing from current effective equipment source: {archetype}")
    category = one(read(ROOT / "common/decisions/categories/KOR_decision_categories.txt"), SHIPBUILDING_CATEGORY)
    require(one(category, "allowed") == parse("tag = KOR"), "shipbuilding category no longer allows Korea")


