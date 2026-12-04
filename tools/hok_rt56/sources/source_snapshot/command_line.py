#20261203_kpopmodder: Preserve source_snapshot command line in the legacy public namespace.
def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--english-check", action="store_true", help="check the pinned English import without rebuilding historical sources")
    parser.add_argument("--import-icons", action="store_true", help="materialize the reviewed artwork bytes without changing donor files")
    parser.add_argument("--import-second-wave", action="store_true", help="materialize only the reviewed second-wave Git inputs in a separate cache")
    parser.add_argument("--export-second-wave-docs", action="store_true", help="preserve the selected upstream specifications, icon manifests and credits byte-for-byte")
    parser.add_argument("--export-policy-docs", action="store_true", help="export the seven reviewed September 23 policy documents")
    args = parser.parse_args()
    if args.english_check:
        verify_english_translation()
        return 0
    changed = ensure_source_snapshot(check_only=args.check)
    print(f"HOK source snapshot: 1014 base + 20 selected overlay = 1031 files; created {changed}")
    icon_changes = ensure_icon_snapshot(check_only=not args.import_icons or args.check)
    print(f"HOK artwork snapshot: 92 assets + 4 reference inputs + documentation; created {icon_changes}")
    second_wave_changes = ensure_second_wave_snapshot(check_only=not args.import_second_wave or args.check)
    print(f"HOK second-wave snapshot: 58 runtime text + 231 DDS + 37 source documents; created {second_wave_changes}")
    if args.export_second_wave_docs or args.check or SECOND_WAVE_DOCUMENTATION_ROOT.exists():
        exported = export_second_wave_documents(check_only=not args.export_second_wave_docs or args.check)
        print(f"HOK second-wave upstream documents: 37 preserved; created {exported}")
    policy_documents = export_policy_documents(check_only=not args.export_policy_docs or args.check)
    print(f"HOK policy delta: 10 runtime inputs + 7 source documents verified; exported {policy_documents}")
    for relative in localisation_update_lock()["runtime_text"]:
        read_localisation_source(relative)
    print("HOK localisation update: 28 immutable Git inputs verified")
    #20261003_kpopmodder: Validate the complete frozen update independently of the donor's future changes.
    lock = material_cycle_lock()
    for group in ("runtime_text", "runtime_assets", "documentation"):
        for relative in lock[group]:
            read_material_cycle_source(relative)
    print("HOK material-cycle snapshot: 6 runtime text + 3 DDS + 11 source documents/assets verified")
    #20261003_kpopmodder: Verify all frozen prose bytes even after the live donor changes.
    verify_prose_snapshot()
    print("HOK prose snapshot: 28 runtime localisation + 2 source documents verified")
    focus_tooltip_update_lock()
    print("HOK focus decision-tooltip: immutable two-line source delta verified")
    prerequisite_update_lock()
    print("HOK focus prerequisites: six immutable source edits + seven source documents verified")
    civic_update_lock()
    print("HOK civic update: 23 runtime text + 8 DDS + 23 source documents/assets verified")
    verify_shipbuilding_snapshot()
    verify_feature_snapshot()
    verify_democratic_layout_snapshot()
    verify_prospecting_snapshot()
    return 0


