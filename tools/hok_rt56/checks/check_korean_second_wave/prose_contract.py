#20261203_kpopmodder: Preserve check_korean_second_wave prose contract in the legacy public namespace.
def prose_entries(data: bytes, relative: str) -> list[tuple[str, str, bytes]]:
    language = Path(relative).parts[1]
    require(data.startswith(b"\xef\xbb\xbf" + f"l_{language}:".encode()), f"prose BOM/header drift: {relative}")
    result = []
    for number, line in enumerate(data.replace(b"\r\n", b"\n").splitlines()[1:], 2):
        if not line.strip() or line.lstrip().startswith(b"#"):
            continue
        match = PROSE_ROW.fullmatch(line)
        require(match is not None, f"malformed prose localisation row: {relative}:{number}")
        result.append((match["key"].decode(), match["version"].decode(), match["value"]))
    require(len(result) == len({key for key, _, _ in result}), f"duplicate prose localisation key: {relative}")
    return result


def prose_description_keys() -> set[str]:
    definitions = {kind: set() for kind in ("idea", "decision", "category")}
    for module in PROSE_CHANGED_COUNTS:
        for kind, directory in (("idea", "common/ideas"), ("decision", "common/decisions"),
                                ("category", "common/decisions/categories")):
            path = ROOT / directory / f"HOK_KOR_{module}.txt"
            if not path.exists():
                continue
            block = read(path)
            if kind == "idea":
                identifiers = named(one(one(block, "ideas"), "country"))
            elif kind == "decision":
                identifiers = {identifier: body for category in named(block).values()
                               for identifier, body in named(category).items()}
            else:
                identifiers = named(block)
            require(not definitions[kind] & identifiers.keys(), f"duplicate prose {kind} consumer IDs: {path}")
            definitions[kind].update(identifiers)
    require({kind: len(ids) for kind, ids in definitions.items()} == {"idea": 93, "decision": 29, "category": 8},
            "prose consumers must remain 93 country ideas, 29 decisions and eight categories")
    descriptions = {identifier + "_desc" for ids in definitions.values() for identifier in ids}
    require(len(descriptions) == 130 and PROSE_PROTECTED <= descriptions,
            "prose consumer namespace or protected descriptions changed")
    return descriptions - PROSE_PROTECTED


def check_prose_update(payloads: dict[str, bytes] | None = None) -> None:
    from korean_second_wave_geography import apply_second_wave_geography
    lock = prose_update_lock()
    require(lock["base_commit"] == "43dbb38ac2553942e898e6093a2a46f0430995fc",
            "prose donor baseline must remain immutable 43dbb38")
    require(set(lock["runtime_text"]) == PROSE_PATHS, "prose update must remain the explicit fourteen localisation pairs")
    require(lock["changed_descriptions_per_channel"] == {"english": 124, "korean": 124},
            "prose update count metadata changed")
    preserved = lock["preserved_runtime"]
    require({FOCUS_PATH, MATERIAL_IDEA_PATH, MATERIAL_DECISION_PATH, MATERIAL_CATEGORY_PATH, MATERIAL_GFX_PATH,
             "descriptor.mod"} <= preserved.keys(), "prose import lacks required unchanged gameplay/presentation pins")
    require(not PROSE_PATHS & preserved.keys(), "prose preserved-runtime pins include approved description outputs")
    for relative, digest in preserved.items():
        #20261005_kpopmodder: Preserve the prose import's historical pins underneath the later decision notice.
        #20261010_kpopmodder: Reverse the six prerequisite edits before applying the historical tooltip reversal.
        #20261107_kpopmodder: Keep immutable prose preservation pins under the split layer.
        data = historical_civic_payload(relative, read_check_payload(ROOT / relative))
        #20261010_kpopmodder: Recover both the focus and royal-idea ancestors before testing unchanged historical pins.
        if relative in (FOCUS_PATH, ROYAL_IDEA_PATH):
            data = remove_royal_update(relative, data)
        if relative == FOCUS_PATH:
            data = remove_focus_tooltip_update(remove_focus_prerequisite_update(data))
        #20261011_kpopmodder: Preserve immutable historical map pins beneath the narrowly audited missile placement repair.
        if relative == "map/buildings.txt":
            data = historical_map_buildings(data)
        require(hashlib.sha256(data).hexdigest().upper() == digest.upper(),
                f"prose update changed preserved gameplay/presentation: {relative}")
    allowed = prose_description_keys()
    #20261107_kpopmodder: The split descriptions must recover their exact previous English/prose ancestors.
    payloads = {relative: read_check_payload(ROOT / relative) for relative in PROSE_PATHS} if payloads is None else payloads
    require(set(payloads) == PROSE_PATHS, "actual prose localisation inventory changed")
    changed_by_language = {language: set() for language in ("english", "korean")}
    for relative, record in lock["runtime_text"].items():
        language = Path(relative).parts[1]
        module = Path(relative).name.removeprefix("HOK_KOR_").removesuffix(f"_l_{language}.yml")
        source = read_prose_source(relative)
        base = subprocess.check_output(git_command() + ["cat-file", "blob", record["base_blob"]])
        previous = previous_prose_source(relative)
        require(base.replace(b"\r\n", b"\n") == previous.replace(b"\r\n", b"\n"),
                f"prose donor baseline differs from the previously imported content: {relative}")
        previous_output = apply_second_wave_geography(relative, previous)
        require(hashlib.sha256(previous_output).hexdigest().upper() == record["previous_output_sha256"].upper(),
                f"prose previous port-output provenance drift: {relative}")
        old_entries, entries = prose_entries(base, relative), prose_entries(source, relative)
        require([(key, version) for key, version, _ in entries] == [(key, version) for key, version, _ in old_entries],
                f"prose key/version/order drift: {relative}")
        old_values, values = {key: value for key, _, value in old_entries}, {key: value for key, _, value in entries}
        changed = {key for key in values if values[key] != old_values[key]}
        require(len(changed) == PROSE_CHANGED_COUNTS[module] and changed == set(record["changed_description_keys"]),
                f"prose description change inventory drift: {relative}: {sorted(changed)}")
        require(changed <= allowed and not changed & PROSE_PROTECTED,
                f"prose touched a name, focus, event, tooltip or protected description: {relative}: {sorted(changed - allowed)}")
        require(not changed_by_language[language] & changed, f"prose changed key appears in multiple modules: {relative}")
        changed_by_language[language].update(changed)
        notes = ([PROSE_COAST_NOTE] if module == "industry_expansion" else [])
        notes += ([PROSE_TONE_NOTE] if module in PROSE_TONE_MODULES else []) + [PROSE_NOTE]
        lines = source.replace(b"\r\n", b"\n").splitlines()
        require(lines[1:1 + len(notes)] == [note.encode() for note in notes],
                f"prose contributor notes missing or displaced: {relative}")
        without_notes = [lines[0], *lines[1 + len(notes):]]
        def unchanged_lines(rows: list[bytes]) -> list[bytes]:
            result = []
            for line in rows:
                match = PROSE_ROW.fullmatch(line)
                if match and match["key"].decode() in changed:
                    line = match[1] + b"<reviewed-description>" + match[5]
                result.append(line)
            return result
        require(unchanged_lines(without_notes) == unchanged_lines(base.replace(b"\r\n", b"\n").splitlines()),
                f"prose changed text, comments or formatting outside reviewed description values: {relative}")
        previous_values = {key: value for key, _, value in prose_entries(previous_output, relative)}
        actual = payloads[relative]
        historical = remove_english_translation(relative, actual)
        require(historical == apply_second_wave_geography(relative, source),
                f"actual prose differs from frozen source/ADR-0005 region contract: {relative}")
        actual_entries, historical_entries = prose_entries(actual, relative), prose_entries(historical, relative)
        require([(key, version) for key, version, _ in actual_entries]
                == [(key, version) for key, version, _ in historical_entries],
                f"translation changed prose key/version/order: {relative}")
        actual_values = {key: value for key, _, value in historical_entries}
        for key in PROSE_PROTECTED & previous_values.keys():
            require(actual_values[key] == previous_values[key], f"prose changed a protected existing description: {relative}/{key}")
        if language == "english":
            counterpart = relative.replace("/english/", "/korean/").replace("_l_english.yml", "_l_korean.yml")
            require(source.decode("utf-8-sig").splitlines()[1:] == read_prose_source(counterpart).decode("utf-8-sig").splitlines()[1:],
                    f"frozen prose language bodies diverged: {relative}")
            require(historical.decode("utf-8-sig").splitlines()[1:] == remove_english_translation(counterpart, payloads[counterpart]).decode("utf-8-sig").splitlines()[1:],
                    f"actual prose language bodies diverged: {relative}")
    require(all(keys == allowed for keys in changed_by_language.values()) and len(allowed) == 124,
            "prose import must change exactly the same 124 permitted descriptions in both channels")


