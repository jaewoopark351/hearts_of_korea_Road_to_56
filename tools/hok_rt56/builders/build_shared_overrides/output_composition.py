#20261203_kpopmodder: Preserve build_shared_overrides output composition in the legacy public namespace.
def build_outputs() -> dict[Path, bytes]:
    verify_sources()
    validate_rt56_difficulty_ownership()
    outputs = {
        Path("common/countries/zz_hok_rt56_colors.txt"): generated_additive_file(
            HOK_ROOT / "common/countries/colors.txt",
            ("KOR", "KJP", "KCH", "RKY", "TWN"),
            "HOK-owned country colours; KOR intentionally overrides the RT56 colour.",
        ),
        Path("common/countries/zz_hok_rt56_cosmetic.txt"): generated_additive_file(
            HOK_ROOT / "common/countries/cosmetic.txt",
            ("KOR_Goguryeo", "KOR_PRK_communism", "KJP_PSJ"),
            "HOK-owned cosmetic-tag colours.",
        ),
        Path("common/names/zz_hok_rt56_names.txt"): generated_additive_file(
            HOK_ROOT / "common/names/00_names.txt",
            ("KOR", "KJP", "KCH", "RKY", "TWN"),
            "HOK-owned random-name pools; KOR intentionally overrides the RT56 pool.",
        ),
        Path("common/intelligence_agencies/zz_hok_rt56_intelligence_agencies.txt"):
            build_intelligence_agency(),
        Path("common/military_industrial_organization/organizations/00_generic_organization.txt"):
            build_generic_mio(),
        Path("common/scripted_triggers/unit_medals_scripted_triggers.txt"):
            build_medal_triggers(),
        Path("common/bookmarks/the_gathering_storm.txt"): build_bookmark(),
        Path("common/scripted_effects/SP_scripted_effects.txt"): build_sp_effects(),
        Path("common/decisions/KOR.txt"): build_kor_decisions(),
        Path("history/general/generic_advisors.txt"): build_generic_advisors(),
        Path("common/characters/zz_hok_rt56_kor_host_references.txt"):
            build_kor_host_references(),
        Path("common/characters/MAN.txt"): build_man_characters(),
    }
    for relative, payload in outputs.items():
        validate_balanced(payload.decode("utf-8"), relative)
    #20261107_kpopmodder: Keep core-recovery state membership aligned with the final Korean split layer.
    from korean_state_split import finalize_outputs
    return finalize_outputs(outputs, owner="shared")


