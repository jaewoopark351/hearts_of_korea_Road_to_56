#20261203_kpopmodder: Preserve build_korean_focus_update output composition in the legacy public namespace.
def build_all() -> dict[Path, bytes]:
    """Return deterministic relative-path outputs without writing any files."""
    inputs = verify_inputs()
    mapping = {**PROVINCE_ID_MAP, **STATE_ID_MAP}
    outputs = {}
    changed = set()
    for relative, original in inputs.items():
        migrated = replace_tokens(original, mapping)
        migrated = apply_post_migration_fixes(relative.as_posix(), migrated)
        if relative == Path("common/national_focus/korea.txt"):
            migrated = add_independent_party_reward(migrated)
        if migrated != original:
            changed.add(relative)
        if relative in PORT_NOTES:
            migrated = add_port_note(migrated, PORT_NOTES[relative])
        outputs[relative] = apply_icon_references(relative, migrated)
    # [2026-09-22]_kpopmodder: Gameplay migrations remain confined to these two files; artwork is checked separately.
    if changed != set(PORT_NOTES):
        unexpected = sorted(path.as_posix() for path in changed ^ set(PORT_NOTES))
        raise ValueError(f"unexpected Korean update transformation coverage: {unexpected}")
    for relative in ICON_ASSET_PATHS:
        outputs[relative] = read_icon_source(relative)
    # [2026-09-23]_kpopmodder: The latest tree already contains its icons and guarded partial-mobilisation reward.
    verify_geography_inputs()
    for name in SECOND_WAVE_RUNTIME_PATHS:
        relative = Path(name)
        original = read_second_wave_source(relative)
        migrated = original
        if relative.suffix == ".txt":
            migrated = replace_tokens(original, mapping)
            migrated = apply_post_migration_fixes(name, migrated)
        migrated = apply_second_wave_geography(name, migrated)
        if name == SECOND_WAVE_FOCUS_PATH:
            migrated = add_port_note(migrated, "# [2026-09-23]_kpopmodder: Merge pinned HOK second-wave content with RT56 IDs, legacy Manchuria integration and ADR-0005 regional conditions.")
        if relative.suffix == ".gfx":
            # Shared shine remains supplied by vanilla; all HOK-owned masks/payloads stay local.
            migrated = migrated.replace(b"gfx/interface/goals/HOK_KOR/shine_overlay.dds", b"gfx/interface/goals/shine_overlay.dds")
        if relative.suffix == ".yml" and not migrated.startswith(b"\xef\xbb\xbf" + f"l_{relative.parts[1]}:".encode()):
            raise ValueError(f"unexpected second-wave localisation BOM/header: {relative}")
        outputs[relative] = migrated
    #20260923_kpopmodder: Apply the PP-only projects and daily-PP reward after historical layers, retaining RT56 state migration.
    for name in policy_update_lock()["runtime_text"]:
        relative = Path(name)
        if relative not in outputs:
            raise ValueError(f"policy update cannot introduce an unreviewed output: {name}")
        migrated = read_policy_source(name)
        if relative.suffix == ".txt":
            migrated = apply_post_migration_fixes(name, replace_tokens(migrated, mapping))
        if relative in PORT_NOTES:
            migrated = add_port_note(migrated, PORT_NOTES[relative])
        if name == "common/ideas/HOK_KOR_democratic_expansion.txt":
            #20260923_kpopmodder: Retain the existing port's six icon contributor notes while updating only policy rewards.
            pattern = rb"(?m)^[ \t]*#[^\r\n]*\r?\n([ \t]*picture = HOK_KOR_[^\r\n]+)"
            prior_notes = {match[1]: match[0] for match in re.finditer(pattern, outputs[relative])}
            if len(prior_notes) != 6 or set(prior_notes) != {match[1] for match in re.finditer(pattern, migrated)}:
                raise ValueError("democratic policy icon comments no longer match the reviewed six references")
            migrated = re.sub(pattern, lambda match: prior_notes[match[1]], migrated)
        outputs[relative] = migrated
    #20260926_kpopmodder: Overlay the author's revised prose while retaining the complete RT56 regional guidance.
    for name, record in localisation_update_lock()["runtime_text"].items():
        relative = Path(name)
        if relative not in outputs or sha256_bytes(outputs[relative]) != record["previous_output_sha256"]:
            raise ValueError(f"unreviewed pre-localisation output: {name}")
        source = read_localisation_source(name)
        keys = lambda data: re.findall(rb"(?m)^[ \t]+([A-Za-z0-9_.-]+):\d+ ", data)
        if keys(source) != keys(outputs[relative]):
            raise ValueError(f"localisation update changed keys or order: {name}")
        outputs[relative] = apply_second_wave_geography(name, source)
    #20261003_kpopmodder: Preserve the historical layers while overlaying the approved country-scope module.
    material = material_cycle_lock()
    for name, record in material["checkout_restoration"].items():
        relative = Path(name)
        if relative not in outputs or sha256_bytes(outputs[relative]) != record["restored_output_sha256"]:
            raise ValueError(f"unreviewed checkout restoration output: {name}")
    if sha256_bytes(outputs[Path(SECOND_WAVE_FOCUS_PATH)]) != material["preserved_runtime"][SECOND_WAVE_FOCUS_PATH]:
        raise ValueError("material-cycle update must preserve the complete prior focus tree")
    for group in ("runtime_text", "runtime_assets"):
        for name, record in material[group].items():
            relative = Path(name)
            if "previous_output_sha256" in record:
                if relative not in outputs or sha256_bytes(outputs[relative]) != record["previous_output_sha256"]:
                    raise ValueError(f"unreviewed pre-material-cycle output: {name}")
            elif relative in outputs:
                raise ValueError(f"material-cycle addition duplicates a generated output: {name}")
            outputs[relative] = read_material_cycle_source(name)
    #20261003_kpopmodder: Overlay only reviewed description prose while preserving RT56 regional guidance and all other values.
    verify_prose_snapshot()
    entry_pattern = rb'(?m)^[ \t]+([A-Za-z0-9_.-]+):(\d+) "((?:[^"\\\r\n]|\\[^\r\n])*)"[ \t]*\r?$'
    for name, record in prose_update_lock()["runtime_text"].items():
        relative = Path(name)
        if relative not in outputs or sha256_bytes(outputs[relative]) != record["previous_output_sha256"]:
            raise ValueError(f"unreviewed pre-prose output: {name}")
        previous = re.findall(entry_pattern, outputs[relative])
        migrated = apply_second_wave_geography(name, read_prose_source(name))
        updated = re.findall(entry_pattern, migrated)
        if (len(previous) != record["key_count"] or len(updated) != record["key_count"]
                or [entry[:2] for entry in previous] != [entry[:2] for entry in updated]):
            raise ValueError(f"prose update changed keys, versions or order: {name}")
        changed = {key.encode() for key in record["changed_description_keys"]}
        for old, new in zip(previous, updated):
            if old != new and new[0] not in changed:
                raise ValueError(f"prose update changed a protected localisation value: {name}/{new[0].decode()}")
        outputs[relative] = migrated
    verify_prose_snapshot()
    #20261005_kpopmodder: Show the existing decision unlock after all prior gameplay and geography layers.
    outputs[Path(SECOND_WAVE_FOCUS_PATH)] = apply_focus_tooltip_update(outputs[Path(SECOND_WAVE_FOCUS_PATH)])
    #20261010_kpopmodder: Apply only the author's six entry/prerequisite changes after all historical RT56 merges.
    outputs[Path(SECOND_WAVE_FOCUS_PATH)] = apply_focus_prerequisite_update(outputs[Path(SECOND_WAVE_FOCUS_PATH)])
    #20261010_kpopmodder: Apply the royal policy/layout delta after all geography and prerequisite merges.
    for relative in royal_update_lock()["runtime_text"]:
        outputs[Path(relative)] = apply_royal_update(relative, outputs[Path(relative)])

    #20261012_kpopmodder: Layer the Korean civic module only after all historical RT56 geography and royal merges.
    civic = civic_update_lock()
    for name, expected in civic["preserved_outputs"].items():
        if Path(name) not in outputs or sha256_bytes(outputs[Path(name)]) != expected:
            raise ValueError(f"civic update changed a preserved generated output: {name}")
    # The legacy decision file retains the original map/event/Manchurian migrations before its three order-gate additions.
    name = "common/decisions/KOR_decision.txt"
    record = civic["runtime_text"][name]
    original = (HOK_ROOT / name).read_bytes()
    if sha256_bytes(original) != record["inherited_source_sha256"]:
        raise ValueError("civic company-order migration ancestor drift")
    outputs[Path(name)] = apply_post_migration_fixes(name, replace_tokens(original, mapping))
    for group in ("runtime_text", "runtime_assets"):
        for name, record in civic[group].items():
            relative = Path(name)
            if "previous_output_sha256" in record:
                if relative not in outputs:
                    raise ValueError(f"civic update cannot replace an unreviewed output: {name}")
                outputs[relative] = apply_civic_update(relative, outputs[relative])
            else:
                if relative in outputs:
                    raise ValueError(f"civic addition duplicates a generated output: {name}")
                data = read_civic_source(relative)
                for edit in record.get("transformations", []):
                    before, after = edit["before"].encode(), edit["after"].encode()
                    if data.count(before) != edit["count"]:
                        raise ValueError(f"civic shared-asset transformation count changed: {name}")
                    data = data.replace(before, after)
                if sha256_bytes(data) != record["output_sha256"]:
                    raise ValueError(f"civic addition differs from its reviewed source transform: {name}")
                outputs[relative] = data
    verify_geography_inputs()
    verify_inputs()
    #20261020_kpopmodder: Apply English after every historical gameplay/prose merge; preserve the Korean channel byte-for-byte.
    for name, record in english_translation_lock()["runtime_text"].items():
        relative = Path(name)
        previous = outputs.get(relative)
        if previous is None:
            previous = (REPO_ROOT / record["previous_snapshot_path"]).read_bytes()
        outputs[relative] = apply_english_translation(name, previous)
    #20261020_kpopmodder: Add the author's naval policy after geography, civic and English merges without copying donor gameplay files.
    verify_shipbuilding_snapshot()
    shipbuilding = shipbuilding_update_lock()
    for group in ("runtime_text", "runtime_assets"):
        for name, record in shipbuilding[group].items():
            relative = Path(name)
            if "previous_output_sha256" in record:
                outputs[relative] = apply_shipbuilding_update(name, outputs[relative])
            else:
                if relative in outputs:
                    raise ValueError(f"shipbuilding addition duplicates a generated output: {name}")
                outputs[relative] = shipbuilding_addition(name)
    #20261031_kpopmodder: Layer only reviewed Korean feature hunks over the host-aware historical outputs.
    verify_feature_snapshot()
    feature = feature_update_lock()
    for group in ("runtime_text", "runtime_assets"):
        for name, record in feature[group].items():
            relative = Path(name)
            if "previous_output_sha256" in record:
                previous = outputs.get(relative)
                if previous is None:
                    previous = (REPO_ROOT / record["previous_snapshot_path"]).read_bytes()
                outputs[relative] = apply_feature_update(name, previous)
            else:
                if relative in outputs:
                    raise ValueError(f"Korean feature addition duplicates an existing output: {name}")
                outputs[relative] = feature_addition(name)
    #20261101_kpopmodder: Compact only selected democratic focus coordinates after every gameplay and RT56 merge.
    verify_democratic_layout_snapshot()
    outputs[Path(SECOND_WAVE_FOCUS_PATH)] = apply_democratic_layout_update(
        SECOND_WAVE_FOCUS_PATH, outputs[Path(SECOND_WAVE_FOCUS_PATH)])
    verify_prospecting_snapshot()
    focus_path = Path(SECOND_WAVE_FOCUS_PATH)
    outputs[focus_path] = apply_prospecting_focus(outputs[focus_path])
    outputs.update(prospecting_additions())
    #20261107_kpopmodder: Verify every preceding generated byte before applying the separate final state-split layer.
    from korean_state_split import finalize_outputs
    return finalize_outputs(outputs, owner="focus")


