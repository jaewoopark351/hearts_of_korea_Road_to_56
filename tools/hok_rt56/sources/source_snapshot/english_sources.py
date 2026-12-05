#20261203_kpopmodder: Preserve source_snapshot english sources in the legacy public namespace.
@lru_cache(maxsize=1)
def english_translation_lock() -> dict:
    lock = json.loads(ENGLISH_TRANSLATION_LOCK_PATH.read_text(encoding="utf-8"))
    if (lock["format"], lock["source_commit"], lock["compatibility_base_commit"],
            len(lock["source_files"]), len(lock["runtime_text"]), len(lock["adapted_values"])) != (
        1, "6f501200f723245636ecf3b246e0d3e74c490422", "bf2b997f9d7ddc1710533e9700b641f2fb9e8ce0", 37, 36, 52
    ):
        raise ValueError("unreviewed English translation source or inventory")
    return lock


@lru_cache(maxsize=1)
def english_comment_translation_lock() -> dict:
    records = json.loads(ENGLISH_COMMENT_LOCK_PATH.read_text(encoding="utf-8"))
    if (len(records) != 6 or records.keys() - english_translation_lock()["runtime_text"].keys()
            or sum(len(record["translations"]) for record in records.values()) != 19):
        raise ValueError("unreviewed English comment translation inventory")
    return records


def _english_archive(relative: str, digest: str) -> bytes:
    path = (REPO_ROOT / relative).resolve()
    path.relative_to(ENGLISH_TRANSLATION_ARCHIVE.resolve())
    data = path.read_bytes()
    if sha256(data) != digest:
        raise ValueError(f"English translation archive drift: {relative}")
    return data


def english_entries(data: bytes) -> dict[str, tuple[str, str]]:
    text = data.decode("utf-8-sig")
    rows = list(ENGLISH_ROW.finditer(text))
    entries = {row[2]: (row[3], row[4]) for row in rows}
    if len(rows) != len(entries):
        raise ValueError("duplicate English translation key")
    for line in text.splitlines()[1:]:
        if line.strip() and not line.lstrip().startswith("#") and ENGLISH_ROW.fullmatch(line) is None:
            raise ValueError(f"unparsed localisation line: {line[:100]}")
    return entries


@lru_cache(maxsize=1)
def _english_source_values() -> dict[str, tuple[str, str]]:
    values = {}
    for relative, record in english_translation_lock()["source_files"].items():
        data = _english_archive(record["snapshot_path"], record["sha256"])
        blob = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
        if blob != record["blob"] or not data.startswith(b"\xef\xbb\xbfl_english:"):
            raise ValueError(f"English immutable Git blob/header drift: {relative}")
        entries = english_entries(data)
        if values.keys() & entries.keys():
            raise ValueError(f"English source key collision: {relative}")
        values.update(entries)
    if len(values) != 2971:
        raise ValueError("English source key inventory drift")
    return values


@lru_cache(maxsize=None)
def english_translation_payload(relative: str) -> bytes:
    lock = english_translation_lock()
    record = lock["runtime_text"][relative]
    previous = _english_archive(record["previous_snapshot_path"], record["previous_output_sha256"])
    sources = _english_source_values()
    def translate(row: re.Match) -> str:
        key, version = row[2], row[3]
        if key in lock["adapted_values"]:
            value = lock["adapted_values"][key]
        else:
            source_version, value = sources[key]
            if source_version != version:
                raise ValueError(f"English key version drift: {relative}/{key}")
        #20261020_kpopmodder: Drop the one inherited trailing space on this translated line so the new diff passes whitespace checks.
        suffix = re.sub(r'[ \t]+(?=\r?$)', '', row[5]) if key == "KOR_anti_air_equipment_2" else row[5]
        return row[1] + value + suffix
    output = ENGLISH_ROW.sub(translate, previous.decode("utf-8-sig")).encode("utf-8-sig")
    if sha256(output) != record["output_sha256"]:
        raise ValueError(f"English translation output drift: {relative}")
    #20261107_kpopmodder: Translate inherited comments after verifying the original English output.
    comments = english_comment_translation_lock().get(relative, {})
    for original, translated in comments.get("translations", {}).items():
        if any(not line.lstrip().startswith("#") or "\n" in line or "\r" in line
               for line in (original, translated)):
            raise ValueError(f"English comment translation must stay commented out: {relative}")
        pattern = rb"(?m)^" + re.escape(original.encode("utf-8")) + rb"(?=\r?$)"
        output, count = re.subn(pattern, lambda _: translated.encode("utf-8"), output)
        if count != 1:
            raise ValueError(f"English comment translation expected one source line: {relative}")
    if comments and sha256(output) != comments["output_sha256"]:
        raise ValueError(f"English comment output drift: {relative}")
    return output


def apply_english_translation(relative: str, data: bytes) -> bytes:
    relative = Path(relative).as_posix()
    record = english_translation_lock()["runtime_text"].get(relative)
    if record is None:
        return data
    comments = english_comment_translation_lock().get(relative, {})
    if sha256(data) not in (record["previous_output_sha256"], record["output_sha256"],
                            comments.get("output_sha256")):
        raise ValueError(f"unreviewed pre-English localisation output: {relative}")
    return english_translation_payload(relative)


def remove_english_translation(relative: str, data: bytes) -> bytes:
    """Recover a byte-exact historical contract only after checking the final translation."""
    relative = Path(relative).as_posix()
    #20261107_kpopmodder: Verify only the new split layer before enforcing the unchanged English translation bytes.
    data = _historical_runtime(relative, data)
    record = english_translation_lock()["runtime_text"].get(relative)
    if record is None:
        return data
    if data != english_translation_payload(relative):
        raise ValueError(f"English localisation differs from reviewed translation: {relative}")
    return _english_archive(record["previous_snapshot_path"], record["previous_output_sha256"])


def verify_english_translation() -> None:
    from collections import Counter
    from english_alignment import historical_bytes as alignment_historical
    lock = english_translation_lock()
    source = _english_source_values()
    expected_paths = set(lock["runtime_text"])
    paths = {p.relative_to(REPO_ROOT).as_posix() for p in (REPO_ROOT / "localisation/english").rglob("*.yml")}
    additions = {p: r for p, r in shipbuilding_update_lock()["runtime_text"].items() if p.startswith("localisation/english/")}
    #20261031_kpopmodder: Extend English only by the reviewed new feature files, retaining every earlier translation contract.
    feature_english = {p: r for p, r in feature_update_lock()["runtime_text"].items() if p.startswith("localisation/english/")}
    prospecting_locales = {p.as_posix(): data for p, data in prospecting_additions().items() if p.suffix == ".yml"}
    prospecting_english = {p for p in prospecting_locales if p.startswith("localisation/english/")}
    #20261107_kpopmodder: Admit exactly one new English state-name file; retain every older file/key contract.
    from korean_state_split_content import additions as state_split_additions
    split_locales = state_split_additions()
    split_english = {"localisation/english/HOK_KOR_state_split_l_english.yml"}
    if set(split_locales) != split_english | {"localisation/korean/HOK_KOR_state_split_l_korean.yml"}:
        raise ValueError("state-split localisation pair allowlist changed")
    #20261108_kpopmodder: Admit only locked new English files; the separate content gate checks their actual bilingual contracts.
    from upstream_content_update import addition_paths as content_addition_paths, build_outputs as content_outputs
    content_english = {p for p in content_addition_paths('focus') if p.startswith('localisation/english/')}
    #20261110_kpopmodder: Admit one exact equipment override file without changing the historical translation inventory or source pins.
    from korean_equipment_localisation import build_outputs as equipment_outputs
    equipment_english = {p: data for p, data in equipment_outputs().items() if p.startswith('localisation/english/')}
    if set(equipment_english) != {'localisation/english/replace/zz_HOK_KOR_equipment_overrides_l_english.yml'}:
        raise ValueError('equipment override English file allowlist changed')
    #20261111_kpopmodder: Admit the exact new bilateral translation without weakening any historical file or key inventory.
    from upstream_us_defense import build_outputs as defense_outputs
    defense_locales = {p:data for p,data in defense_outputs().items() if p.startswith('localisation/')}
    defense_english = {'localisation/english/HOK_KOR_us_defense_l_english.yml'}
    if set(defense_locales) != defense_english | {'localisation/korean/HOK_KOR_us_defense_l_korean.yml'}:
        raise ValueError('bilateral defence localisation pair allowlist changed')
    #20261120_kpopmodder: Admit only the three locked democratic English additions and check all eight current locale outputs.
    from upstream_democratic_support import build_outputs as democratic_outputs, OLD as democratic_old
    democratic_locales = {p:data for p,data in democratic_outputs().items() if p.startswith('localisation/')}
    democratic_english = {p for p in democratic_locales if p.startswith('localisation/english/') and p not in democratic_old}
    if democratic_english != {f'localisation/english/HOK_KOR_{topic}_l_english.yml' for topic in ('chinese_government','democratic_intelligence','democratic_support')}:
        raise ValueError('democratic English file allowlist changed')
    if paths != expected_paths | additions.keys() | feature_english.keys() | prospecting_english | split_english | content_english | equipment_english.keys() | defense_english | democratic_english:
        raise ValueError("English output file inventory differs from the reviewed translation layers")
    for relative, expected in democratic_locales.items():
        if (REPO_ROOT / relative).read_bytes() != expected:
            raise ValueError(f'democratic locale output drift: {relative}')
    for relative, expected in equipment_english.items():
        if (REPO_ROOT / relative).read_bytes() != expected:
            raise ValueError(f'equipment override English output drift: {relative}')
    for relative in content_english:
        if (REPO_ROOT/relative).read_bytes() != content_outputs()[relative]:
            raise ValueError(f'new CNDP English output drift: {relative}')
    for relative, expected in defense_locales.items():
        if (REPO_ROOT/relative).read_bytes() != expected:
            raise ValueError(f'bilateral defence localisation output drift: {relative}')
    en_defense = english_entries(defense_locales[next(iter(defense_english))])
    ko_defense = english_entries(defense_locales['localisation/korean/HOK_KOR_us_defense_l_korean.yml'])
    if len(en_defense) != 36 or en_defense.keys() != ko_defense.keys():
        raise ValueError('bilateral defence bilingual key inventory drift')
    for key, (version, value) in en_defense.items():
        ko_version, ko_value = ko_defense[key]
        if (version != ko_version or Counter(ENGLISH_TOKENS.findall(value)) != Counter(ENGLISH_TOKENS.findall(ko_value))
                or value.count(r'\n') != ko_value.count(r'\n')):
            raise ValueError(f'bilateral defence protected translation token drift: {key}')
    print('PASS Korean-American defence English: one separate English file, 36 bilingual keys; historical inventories preserved')
    hangul = re.compile(r"[\u1100-\u11ff\u302e-\u302f\u3130-\u318f\ua960-\ua97f\uac00-\ud7ff\uffa0-\uffdc]")
    for relative in sorted(paths):
        if hangul.search((REPO_ROOT / relative).read_text(encoding="utf-8-sig")):
            raise ValueError(f"Hangul remains in English localisation: {relative}")
    keys, changed, added = set(), set(lock["changed_common_keys"]), set(lock["port_only_keys"])
    if len(changed) != 25 or len(added) != 27 or changed & added or changed | added != lock["adapted_values"].keys():
        raise ValueError("English RT56-specific translation allowlist drift")
    for relative, record in lock["runtime_text"].items():
        #20261107_kpopmodder: Preserve historical translation and Korean-source hashes under exact split reversal.
        actual = _historical_runtime(relative, (REPO_ROOT / relative).read_bytes())
        remove_english_translation(relative, actual)
        korean_path = relative.replace("/english/", "/korean/").replace("_l_english.yml", "_l_korean.yml")
        korean = _historical_runtime(korean_path, (REPO_ROOT / korean_path).read_bytes())
        if sha256(korean) != lock["preserved_korean"][korean_path]:
            raise ValueError(f"English import changed its Korean source: {korean_path}")
        previous = _english_archive(record["previous_snapshot_path"], record["previous_output_sha256"])
        english_rows, korean_rows = english_entries(actual), english_entries(korean)
        if list(english_rows) != list(english_entries(previous)) or english_rows.keys() != korean_rows.keys():
            raise ValueError(f"English import changed keys/order: {relative}")
        if len(english_rows) != record["key_count"] or keys & english_rows.keys():
            raise ValueError(f"English output key count/collision: {relative}")
        keys.update(english_rows)
        for key, (version, value) in english_rows.items():
            kr_version, kr_value = korean_rows[key]
            if version != kr_version or Counter(ENGLISH_TOKENS.findall(value)) != Counter(ENGLISH_TOKENS.findall(kr_value)):
                raise ValueError(f"English protected token/version drift: {relative}/{key}")
            if value.count(r"\n") != kr_value.count(r"\n") or re.search(r"[\uac00-\ud7a3]", value):
                raise ValueError(f"English newline/untranslated Korean: {relative}/{key}")
    if (len(keys), len(keys & source.keys()), len(keys - source.keys()), len(source.keys() - keys)) != (2743, 2716, 27, 255):
        raise ValueError("English target/reuse/exclusion key inventory drift")
    if keys - source.keys() != added or source.keys() - keys != set(lock["excluded_source_keys"]):
        raise ValueError("English target contains an unreviewed source-only or missing port key")
    extra_keys = set()
    for relative in additions:
        data = (REPO_ROOT / relative).read_bytes()
        if data != shipbuilding_addition(relative):
            raise ValueError(f"shipbuilding English output drift: {relative}")
        korean_path = relative.replace("/english/", "/korean/").replace("_l_english.yml", "_l_korean.yml")
        korean = (REPO_ROOT / korean_path).read_bytes()
        if korean != shipbuilding_addition(korean_path):
            raise ValueError("shipbuilding Korean source drift")
        en_rows, ko_rows = english_entries(data), english_entries(korean)
        if en_rows.keys() != ko_rows.keys() or keys & en_rows.keys():
            raise ValueError("shipbuilding bilingual/new-English key collision")
        for key, (version, value) in en_rows.items():
            kr_version, kr_value = ko_rows[key]
            if (version != kr_version or Counter(ENGLISH_TOKENS.findall(value)) != Counter(ENGLISH_TOKENS.findall(kr_value))
                    or value.count(r"\n") != kr_value.count(r"\n") or re.search(r"[\uac00-\ud7a3]", value)):
                raise ValueError(f"shipbuilding English protected text drift: {key}")
        extra_keys.update(en_rows)
    if len(extra_keys) != 4:
        raise ValueError("shipbuilding English must add exactly four keys")
    print("PASS English translation: 37 files, 2747 keys; historical 2691 reused, 25 adapted, 27 port-only, 255 excluded; four shipbuilding strings translated")
    #20261107_kpopmodder: Check the prospecting locale pair under the same new-key and protected-token rules as the DLC features.
    new_keys = set()
    new_english_paths = (*feature_english, *sorted(prospecting_english))
    for relative in new_english_paths:
        korean_path = relative.replace("/english/", "/korean/").replace("_l_english.yml", "_l_korean.yml")
        if relative in prospecting_english:
            expected_english, expected_korean = prospecting_locales[relative], prospecting_locales[korean_path]
        else:
            expected_english, expected_korean = feature_addition(relative), feature_addition(korean_path)
        #20261107_kpopmodder: Restore only a hash-verified final split layer before enforcing the original feature/prospecting locale bytes.
        data = _historical_runtime(relative, (REPO_ROOT / relative).read_bytes())
        if data != expected_english:
            raise ValueError(f"new Korean English output drift: {relative}")
        korean = _historical_runtime(korean_path, (REPO_ROOT / korean_path).read_bytes())
        if korean != expected_korean:
            raise ValueError(f"new Korean Korean output drift: {korean_path}")
        en_rows, ko_rows = english_entries(data), english_entries(korean)
        if en_rows.keys() != ko_rows.keys() or (keys | extra_keys | new_keys) & en_rows.keys():
            raise ValueError(f"new Korean bilingual key collision: {relative}")
        for key, (version, value) in en_rows.items():
            kr_version, kr_value = ko_rows[key]
            if (version != kr_version or Counter(ENGLISH_TOKENS.findall(value)) != Counter(ENGLISH_TOKENS.findall(kr_value))
                    or value.count(r"\n") != kr_value.count(r"\n") or re.search(r"[\uac00-\ud7a3]", value)):
                raise ValueError(f"new Korean English protected text drift: {key}")
        new_keys.update(en_rows)
    print(f"PASS Korean feature and prospecting English: {len(new_english_paths)} files, {len(new_keys)} additional translated keys")
    #20261107_kpopmodder: Check the separately scoped new names without changing the historical key totals.
    for relative in split_english:
        korean_path = relative.replace("/english/", "/korean/").replace("_l_english.yml", "_l_korean.yml")
        data, korean = alignment_historical(relative, (REPO_ROOT / relative).read_bytes()), (REPO_ROOT / korean_path).read_bytes()
        if data != split_locales[relative] or korean != split_locales[korean_path]:
            raise ValueError("state-split bilingual state-name output drift")
        en_rows, ko_rows = english_entries(data), english_entries(korean)
        if len(en_rows) != 12 or en_rows.keys() != ko_rows.keys() or (keys | extra_keys | new_keys) & en_rows.keys():
            raise ValueError("state-split state-name key count or collision")
        if any(not key.startswith("HOK_KOR_STATE_") for key in en_rows):
            raise ValueError("state-split introduced a shared foreign-state localisation key")
    print("PASS Korean state-split English: one separate English file, twelve stable HOK-specific names; historical inventories preserved")
    #20261107_kpopmodder: Check the actual port-only successor-name substitutions as well as the unchanged historical feature contract.
    from korean_state_split import compat_before as split_compat_before
    from korean_state_split_content import port_localisation_outputs
    research_locales = port_localisation_outputs(split_compat_before)
    for relative, expected in research_locales.items():
        if alignment_historical(relative, (REPO_ROOT / relative).read_bytes()) != expected:
            raise ValueError(f"state-split research-location locale drift: {relative}")
    print("PASS Korean research-location tooltips: two locale files; naval South Gyeongsang and nuclear South Hamgyeong; historical feature bytes preserved")


