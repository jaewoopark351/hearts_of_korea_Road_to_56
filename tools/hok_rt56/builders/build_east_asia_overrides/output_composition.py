#20261203_kpopmodder: Preserve build_east_asia_overrides output composition in the legacy public namespace.
def build_all() -> dict[str, bytes]:
    builders = {
        "common/scripted_triggers/JAP_scripted_triggers.txt": build_jap_scripted_triggers,
        "events/WTT_Japan.txt": build_wtt_japan,
        "events/SEA_Japan.txt": build_sea_japan,
        "events/ElectionEvents.txt": build_election_events,
        "common/decisions/JAP.txt": build_jap_decisions,
        "common/decisions/HOK_RT56_JAP.txt": build_hok_jap_decisions,
        "common/national_focus/china_shared_TSR.txt": build_china_shared,
        "common/on_actions/14_sea_on_actions.txt": build_on_actions,
        "events/WTT_PRC.txt": build_wtt_prc,
        "events/r56_japan.txt": build_r56_japan,
        "history/countries/JAP - Japan.txt": build_jap_history,
        "history/units/JAP_1936.txt": build_jap_1936_oob,
        "history/units/JAP_1936_nsb.txt": build_jap_1936_nsb_oob,
        "history/units/JAP_1936_naval_legacy.txt": build_jap_1936_naval_legacy_oob,
        "common/peace_conference/ai_peace/SOV.txt": build_sov_peace_ai,
        "common/peace_conference/ai_peace/USA.txt": build_usa_peace_ai,
    }
    outputs: dict[str, bytes] = {}
    old_state_alternatives = "|".join(map(str, sorted(OLD_HOK_STATE_IDS)))
    old_pattern = re.compile(rf"(?<![0-9])(?:{old_state_alternatives})(?![0-9])")
    for relative, builder in builders.items():
        text, fmt = builder()
        validate_braces(text, relative)
        match = old_pattern.search(re.sub(r"#.*", "", text))
        if match:
            raise BuildError(f"{relative}: stale HOK state ID remains: {match.group(0)}")
        outputs[relative] = encode_text(text, fmt)
    #20261107_kpopmodder: Finish shared Korean references with the independently pinned 15-state integration.
    from korean_state_split import finalize_outputs
    return finalize_outputs(outputs, owner="east-asia")


