#20261203_kpopmodder: Preserve prune_non_korean_content output composition in the legacy public namespace.
def outputs() -> dict[str, bytes]:
    verify_sources()
    generated = {
        "common/game_rules/hok_game_rules.txt": build_game_rules(),
        "common/country_leader/00_hok_traits.txt": build_country_leader_traits(),
        "events/NewsEvents_KOR.txt": build_news_events(),
        "interface/decisions_HoK.gfx": build_decision_gfx(),
        "interface/eventpictures_HoK.gfx": build_eventpictures_gfx(),
        "interface/goals_HoK.gfx": build_gfx_without_named_sprites(
            "interface/goals_HoK.gfx", "SpriteType", REMOVE_UNUSED_FOCUS_SPRITES
        ),
        "interface/goals_shine_HoK.gfx": build_gfx_without_named_sprites(
            "interface/goals_shine_HoK.gfx",
            "SpriteType",
            tuple(f"{name}_shine" for name in REMOVE_UNUSED_FOCUS_SPRITES),
        ),
        "interface/ideas_HoK.gfx": build_gfx_without_named_sprites(
            "interface/ideas_HoK.gfx", "spriteType", REMOVE_JAP_IDEA_SPRITES
        ),
        "interface/characters_HoK.gfx": build_gfx_without_named_sprites(
            "interface/characters_HoK.gfx", "spriteType", REMOVE_JAP_CHARACTER_SPRITES
        ),
        "music/hok_music.asset": build_music_asset(),
        "localisation/english/HoK_music_l_english.yml": remove_localisation_keys(
            (HOK_ROOT / "localisation/english/HoK_music_l_english.yml").read_bytes(),
            {"Minshu_ikki"},
        ),
        "localisation/korean/HoK_music_l_korean.yml": remove_localisation_keys(
            (HOK_ROOT / "localisation/korean/HoK_music_l_korean.yml").read_bytes(),
            {"Minshu_ikki"},
        ),
        "localisation/english/HoK_start_game_setup_l_english.yml": build_setup_localisation(
            "localisation/english/HoK_start_game_setup_l_english.yml"
        ),
        "localisation/korean/HoK_start_game_setup_l_korean.yml": build_setup_localisation(
            "localisation/korean/HoK_start_game_setup_l_korean.yml"
        ),
        "localisation/english/korea_event_l_english.yml": build_event_localisation(
            "localisation/english/korea_event_l_english.yml"
        ),
        "localisation/korean/korea_event_l_korean.yml": build_event_localisation(
            "localisation/korean/korea_event_l_korean.yml"
        ),
    }
    #20261020_kpopmodder: Preserve the pinned English layer after the historical Korea-only pruning.
    #20261109_kpopmodder: Keep the terminal terminology revision when this owner rebuilds the Korean event text.
    from review_followup import finalize_outputs
    return finalize_outputs({
        relative: apply_english_translation(relative, data)
        for relative, data in generated.items()
    })


