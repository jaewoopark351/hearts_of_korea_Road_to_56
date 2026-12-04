#20261203_kpopmodder: Preserve build_korean_focus_update output protection in the legacy public namespace.
def preflight(outputs: dict[Path, bytes]) -> None:
    if set(outputs) != set(OUTPUT_PATHS):
        raise ValueError(f"Korean update outputs must match the {len(OUTPUT_PATHS)} reviewed source paths")
    #20261109_kpopmodder: Protect terminal English bytes and admit only their exact registered immediate ancestor.
    from english_terminology import lock as terminology_lock, preflight_outputs as terminology_preflight
    terminology_preflight(outputs)
    terminology_outputs = terminology_lock()["outputs"]
    #20261110_kpopmodder: Accept only the independently proven old/new bytes for the final industry update.
    from upstream_industry_update import lock as industry_lock, preflight_outputs as industry_preflight
    industry_preflight(outputs)
    industry_outputs = industry_lock()["outputs"]
    #20261114_kpopmodder: Admit only the exact commander predecessor after its independent raw-output guard.
    from upstream_commanders import lock as commander_lock, preflight_outputs as commander_preflight
    commander_preflight(outputs)
    commander_outputs = commander_lock()["outputs"]
    errors = []
    for relative, expected in outputs.items():
        destination = (REPO_ROOT / relative).resolve()
        destination.relative_to(REPO_ROOT)
        temporary = destination.with_name(destination.name + ".hok-focus.tmp")
        if temporary.exists():
            errors.append(f"refusing to overwrite existing temporary file: {temporary}")
        if not destination.exists():
            continue
        if not destination.is_file():
            errors.append(f"output is not a regular file: {relative}")
            continue
        current = destination.read_bytes()
        if current == expected:
            continue
        accepted = ACCEPTED_PRIOR_OUTPUT_HASHES.get(relative)
        accepted_hashes = {accepted, CHECKOUT_RESTORATION_HASHES.get(relative)}
        terminology_record = terminology_outputs.get(relative.as_posix())
        if terminology_record:
            accepted_hashes.add(terminology_record["previous_sha256"])
        industry_record = industry_outputs.get(relative.as_posix())
        if industry_record:
            accepted_hashes.add(industry_record["previous_sha256"])
        #20261111_kpopmodder: Advance only the exact previous bilateral-defense inputs when an older writer applies this module.
        defense_record = defense_lock()['outputs'].get(relative.as_posix())
        if defense_record and defense_record['previous_sha256']:
            accepted_hashes.add(defense_record['previous_sha256'])
        commander_record = commander_outputs.get(relative.as_posix())
        if commander_record:
            accepted_hashes.add(commander_record["previous_sha256"])
        #20261107_kpopmodder: Permit only the frozen immediate pre-split output as the new overlay's source.
        from korean_state_split import lock as state_split_lock
        split_record = state_split_lock().get("outputs", {}).get(relative.as_posix(), {})
        if split_record.get("previous_sha256"):
            accepted_hashes.add(split_record["previous_sha256"])
        if relative == Path(SECOND_WAVE_FOCUS_PATH):
            accepted_hashes.add(prospecting_lock()["focus"]["previous_output_sha256"])
        if relative.as_posix() in english_comment_translation_lock():
            accepted_hashes.add(english_translation_lock()["runtime_text"][relative.as_posix()]["output_sha256"])
        if sha256_bytes(current) not in accepted_hashes:
            errors.append(f"refusing to overwrite independently changed file: {relative}")
    if errors:
        raise RuntimeError("\n".join(errors))


