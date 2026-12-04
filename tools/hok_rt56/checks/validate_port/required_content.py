#20261203_kpopmodder: Preserve validate_port required content in the legacy public namespace.
def check_required_content(result: Validation) -> None:
    assertions = {
        "common/achievements/HoK_achievements.txt": ("unique_id = hok_rt56_achievements",),
        "common/characters/KOR.txt": (
            "KOR_syngman_rhee={",
            "KOR_yi_kang = {",
            "KOR_kim_il_sung = {",
            "KOR_yi_un={",
            "KOR_pak_hon_yong = {",
        ),
        "common/ai_strategy/r56_KOR.txt": ("KOR_Gu_Kim",),
        "common/military_industrial_organization/organizations/KOR_organization.txt": (
            "KOR_hanjin_air_organization = {",
            "original_tag = NKR",
            "controls_state = 525",
        ),
        "common/units/names_divisions/KOR_names_divisions.txt": ("KOR_MOT_01",),
        "history/countries/KOR - Korea.txt": (
            "RT56 globally activates transport_plane_equipment_1",
        ),
        "sound/r56_vo_Korean.asset": (
            "compressor =",
            'name = "kor_Positive_005"',
            "volume = 1.0",
        ),
        "gfx/entities/kor_planes.gfx": (
            'name = "hok_rt56_KOR_plane_light_mesh"',
            'name = "hok_rt56_KOR_plane_medium_mesh"',
            'name = "hok_rt56_KOR_plane_heavy_mesh"',
        ),
        "gfx/entities/_HoK_units_planes.asset": (
            'name = "hok_rt56_KOR_light_plane_entity"',
            'name = "hok_rt56_KOR_medium_plane_entity"',
            'name = "hok_rt56_KOR_heavy_plane_entity"',
            'name = "supply"',
        ),
        "gfx/interface/equipmentdesigner/graphic_db/00_hok_plane_icons.txt": (
            "hok_rt56_KOR_light_plane_entity",
            "hok_rt56_KOR_medium_plane_entity",
            "hok_rt56_KOR_heavy_plane_entity",
        ),
        "localisation/english/replace/HoK_countries_l_english.yml": (
            "PHI_free_democratic:",
            "PHI_free_democratic_DEF:",
            "PHI_free_democratic_ADJ:",
        ),
        "localisation/korean/replace/HoK_countries_l_korean.yml": (
            "PHI_free_democratic:",
            "PHI_free_democratic_DEF:",
            "PHI_free_democratic_ADJ:",
        ),
        "map/definition.csv": ("13535;", "13568;"),
    }
    before = len(result.errors)
    for relative_name, needles in assertions.items():
        path = ROOT / relative_name
        if not path.is_file():
            result.error(f"{relative_name}: required output missing")
            continue
        text = read_utf8(path)
        for needle in needles:
            if needle not in text:
                result.error(f"{relative_name}: required merged content missing: {needle!r}")
    try:
        require_kor_host_character_reference()
    except (OSError, UnicodeDecodeError, ValueError) as exc:
        result.error(f"KOR host-character reference closure: {exc}")
    if len(result.errors) == before:
        result.passed("required KOR merge assertions: present; MAN uses guarded native KOR advisor checks")


