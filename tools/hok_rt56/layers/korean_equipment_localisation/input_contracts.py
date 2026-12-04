#20261203_kpopmodder: Preserve korean_equipment_localisation input contracts in the legacy public namespace.
@lru_cache(maxsize=1)
def lock() -> dict:
    config = json.loads(LOCK_PATH.read_text(encoding='utf-8'))
    if (config.get('format') != 1 or config.get('revision') != '2026-11-10-equipment-localisation-v6-host-merge-dependency'
            or config.get('base_commit') != '2523bf455514c79a3538f0475dc922329afb185d'
            or tuple(config.get('conflict_keys', ())) != CONFLICT_KEYS
            or tuple(config.get('additional_keys', ())) != ADDITIONAL_KEYS
            or tuple(config.get('guard_keys', ())) != GUARD_KEYS
            or set(config.get('outputs', {})) != {output_path(locale) for locale in LOCALES} | {DESCRIPTOR}
            or set(config.get('superseded_outputs', {})) != superseded_paths()
            or config.get('filename_candidate', {}).get('previous_ledger_sha256') != PREVIOUS_LEDGER_HASHES[-1]
            or tuple(config.get('accepted_previous_ledger_sha256', ())) != PREVIOUS_LEDGER_HASHES
            or config.get('descriptor_input', {}).get('commit') != '2523bf455514c79a3538f0475dc922329afb185d'
            or config.get('descriptor_input', {}).get('blob') != '4c1fd9af7d752bef207285980fe9854a4f4086bd'
            or config.get('descriptor_input', {}).get('before_sha256') != 'AA150D6CE82A7779C3D4C3FCDC962A82FA269327F005330B565723CA87BBE247'
            or config.get('descriptor_input', {}).get('checkout') != 'raw'
            or config.get('korean_host_merge', {}).get('snapshot') != 'host/translation/localisation/korean/replace/r56e_equip_motor_mech_l_korean.yml'
            or config.get('korean_host_merge', {}).get('sha256') != '322541C886E096ECDC4C6F9EEA9DCE36EDA29911010EEE3B7B4AB482C0072974'
            or config.get('korean_host_merge', {}).get('entry_count') != 1308
            or config.get('korean_host_merge', {}).get('changed_kor_count') != 17
            or config.get('korean_host_merge', {}).get('preserved_non_kor_count') != 1291
            or not re.fullmatch(r'[A-F0-9]{64}', config.get('descriptor_projected_ledger_sha256', ''))):
        raise ValueError('unreviewed equipment localisation revision or scope')
    return config


def frozen(relative: str, expected: str) -> bytes:
    path = (SNAPSHOT / relative).resolve()
    path.relative_to(SNAPSHOT.resolve())
    data = path.read_bytes()
    if sha(data) != expected:
        raise ValueError(f'equipment frozen source drift: {relative}')
    return data


def original_bytes(locale: str) -> bytes:
    record = lock()['originals'][locale]
    return frozen(record['snapshot'], record['sha256'])


#20261110_kpopmodder: Preserve the exact translation input and prove that only the seventeen reviewed value spans change.
def korean_host_bytes() -> bytes:
    record = lock()['korean_host_merge']
    return frozen(record['snapshot'], record['sha256'])


