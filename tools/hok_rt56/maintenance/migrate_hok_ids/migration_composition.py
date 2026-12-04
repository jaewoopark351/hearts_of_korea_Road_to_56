#20261203_kpopmodder: Preserve migrate_hok_ids migration composition in the legacy public namespace.
def source_targets() -> list[tuple[str, bytes, bytes]]:
    mapping = {**PROVINCE_ID_MAP, **STATE_ID_MAP}
    targets: list[tuple[str, bytes, bytes]] = []
    for root_name in TEXT_ROOTS:
        source_root = HOK_ROOT / root_name
        for source in source_root.rglob("*"):
            if not source.is_file() or source.suffix.lower() not in TEXT_SUFFIXES:
                continue
            relative = source.relative_to(HOK_ROOT).as_posix()
            # [2026-09-22]_kpopmodder: The Korean update builder owns all 20 selected files.
            if relative in FOCUS_UPDATE_PATHS:
                continue
            if relative.startswith("history/states/") or relative in SHARED_MERGE_PATHS:
                continue
            destination = REPO_ROOT / Path(relative)
            if not destination.is_file():
                continue
            original = source.read_bytes()
            migrated = replace_tokens(original, mapping)
            if relative.endswith("HoK_state_name_l_english.yml") or relative.endswith(
                "HoK_state_name_l_korean.yml"
            ):
                migrated = migrated.replace(b"STATE_1088", b"STATE_1147")
            migrated = apply_post_migration_fixes(relative, migrated)
            if migrated != original:
                #20261020_kpopmodder: Match the archived runtime CRLF convention before the strict historical-input hash check.
                if relative.startswith("localisation/english/"):
                    migrated = migrated.replace(b"\r\n", b"\n").replace(b"\n", b"\r\n")
                #20261020_kpopmodder: ID-migration rebuilds must retain the exact approved English output.
                #20261107_kpopmodder: Verify the exact migrated ancestor, then retain the reviewed final split output.
                expected = _finalize_migration(relative, apply_english_translation(relative, migrated))
                targets.append((relative, original, expected))
    return sorted(targets)


