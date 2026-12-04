#20261203_kpopmodder: Preserve validate_port command line in the legacy public namespace.
def main() -> int:
    result = Validation()
    run_generator_checks(result)
    check_script_structure(result)
    check_descriptor(result)
    check_banned_tokens(result)
    check_localisation(result)
    check_hok_event_assets_and_localisation(result)
    check_logical_ids(result)
    check_manchuria_state_coverage(result)
    check_required_content(result)

    print("STATIC PORT VALIDATION")
    for message in result.passes:
        print(f"PASS  {message}")
    for message in result.warnings:
        print(f"WARN  {message}")
    for message in result.errors:
        print(f"ERROR {message}")
    print(
        f"SUMMARY pass={len(result.passes)} warning={len(result.warnings)} "
        f"error={len(result.errors)}"
    )
    print(
        "RUNTIME NOT PROVEN: launcher discovery/load order, engine parse/load, main menu, "
        "new game, unpause, DLC paths, localisation UI, save compatibility, and multiplayer."
    )
    return 1 if result.errors else 0


