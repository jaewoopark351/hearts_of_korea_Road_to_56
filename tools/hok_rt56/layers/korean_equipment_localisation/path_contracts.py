#20261203_kpopmodder: Preserve korean_equipment_localisation path contracts in the legacy public namespace.
def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest().upper()


def original_path(locale: str) -> str:
    return f'localisation/{locale}/korea_equipment_l_{locale}.yml'


def output_path(locale: str) -> str:
    #20261110_kpopmodder: Keep the Korean exact-path merge proven with the explicit RTK dependency; retain the English payload.
    if locale == 'korean':
        return 'localisation/korean/replace/r56e_equip_motor_mech_l_korean.yml'
    return f'localisation/{locale}/replace/zz_HOK_KOR_equipment_overrides_l_{locale}.yml'


def superseded_output_path(locale: str) -> str:
    return f'localisation/{locale}/replace/HOK_KOR_equipment_overrides_l_{locale}.yml'


def superseded_paths() -> set[str]:
    return {superseded_output_path(locale) for locale in LOCALES} | {
        'localisation/replace/zz_HOK_KOR_equipment_overrides_l_korean.yml',
        'localisation/korean/replace/zz_HOK_KOR_equipment_overrides_l_korean.yml'}


