#20261203_kpopmodder: Preserve migrate_hok_ids targeted repairs in the legacy public namespace.
def apply_post_migration_fixes(relative: str, data: bytes) -> bytes:
    """Apply reviewed identity/reference fixes after numeric ID migration."""
    if relative == "events/korea.txt":
        data = re.sub(
            rb"(?m)^(\xef\xbb\xbf)?([ \t]*add_namespace[ \t]*=[ \t]*)KOR_events([ \t]*\r?$)",
            rb"\1\2kor_events\3",
            data,
        )
        data = re.sub(
            rb"(\bid[ \t]*=[ \t]*)KOR_events\.(?=[0-9])",
            rb"\1kor_events.",
            data,
        )
        data = repair_korea_events(data)
    elif relative == "common/decisions/KOR_decision.txt":
        data = re.sub(
            rb"(\bcountry_event[ \t]*=[ \t]*)KOR_events\.(?=[0-9])",
            rb"\1kor_events.",
            data,
        )
    elif relative == "common/achievements/HoK_achievements.txt":
        data = data.replace(
            b"HoK_achievements_2898629778", b"hok_rt56_achievements"
        )
    elif relative in {
        "localisation/english/HoK_achievements_l_english.yml",
        "localisation/korean/HoK_achievements_l_korean.yml",
    }:
        data = data.replace(
            b"HoK_achievements_2898629778", b"hok_rt56_achievements"
        )
    elif relative in {
        "localisation/english/replace/HoK_countries_l_english.yml",
        "localisation/korean/replace/HoK_countries_l_korean.yml",
    }:
        data = repair_country_localisation(relative, data)
    if relative in {
        "common/decisions/KOR_decision.txt",
        "common/national_focus/korea.txt",
        "common/on_actions/gookppong_on_actions.txt",
        "events/korea.txt",
    }:
        data = repair_manchuria_state_coverage(relative, data)
    return data


