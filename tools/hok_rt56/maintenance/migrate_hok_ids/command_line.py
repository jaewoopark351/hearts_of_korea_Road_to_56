#20261203_kpopmodder: Preserve migrate_hok_ids command line in the legacy public namespace.
def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--apply", action="store_true", help="write the reviewed ID migration")
    parser.add_argument("--list", action="store_true", help="list affected HOK-owned files")
    args = parser.parse_args()
    if not args.apply and not args.list:
        parser.error("choose --apply or --list")

    targets = source_targets()
    changed = 0
    for relative, original, migrated in targets:
        destination = (REPO_ROOT / Path(relative)).resolve()
        destination.relative_to(REPO_ROOT)
        #20261107_kpopmodder: Compare strict old ancestors while keeping all production writes on the final split layer.
        final_migrated = migrated
        migrated = _migration_ancestor(relative, final_migrated)
        raw_current = destination.read_bytes()
        current = _migration_ancestor(relative, raw_current)
        legacy_migrated = replace_tokens(original, {**PROVINCE_ID_MAP, **STATE_ID_MAP})
        if relative.endswith("HoK_state_name_l_english.yml") or relative.endswith(
            "HoK_state_name_l_korean.yml"
        ):
            legacy_migrated = legacy_migrated.replace(b"STATE_1088", b"STATE_1147")
        if current == migrated:
            status = "already-migrated"
            if raw_current != final_migrated and final_migrated != migrated:
                status = "would-finalize"
                if args.apply:
                    temporary = destination.with_name(destination.name + ".hok-id.tmp")
                    temporary.write_bytes(final_migrated)
                    temporary.replace(destination)
                    status = "finalized"
                    changed += 1
        elif canonical_text_bytes(current) == canonical_text_bytes(migrated):
            status = "would-normalize"
            if args.apply:
                temporary = destination.with_name(destination.name + ".hok-id.tmp")
                temporary.write_bytes(final_migrated)
                temporary.replace(destination)
                status = "normalized"
                changed += 1
        elif canonical_text_bytes(apply_post_migration_fixes(relative, current)) == canonical_text_bytes(
            migrated
        ):
            status = "would-finish-migration"
            if args.apply:
                temporary = destination.with_name(destination.name + ".hok-id.tmp")
                temporary.write_bytes(final_migrated)
                temporary.replace(destination)
                status = "migration-finished"
                changed += 1
        elif current == original or current == legacy_migrated:
            status = "would-migrate"
            if args.apply:
                temporary = destination.with_name(destination.name + ".hok-id.tmp")
                temporary.write_bytes(final_migrated)
                temporary.replace(destination)
                status = "migrated"
                changed += 1
        else:
            print(
                f"ERROR: refusing to overwrite independently changed file: {relative}",
                file=sys.stderr,
            )
            return 2
        print(f"{status:16} {relative}")
    print(f"files={len(targets)} newly-written={changed}")
    return 0


