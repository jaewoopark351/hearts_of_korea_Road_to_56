#20261203_kpopmodder: Preserve check_korean_second_wave civic presentation in the legacy public namespace.
def check_civic_presentation(payloads: dict[str, bytes], documents: dict[str, Block]) -> None:
    locales = {relative: data for relative, data in payloads.items() if relative.endswith(".yml")}
    require(len(locales) == 6, "civic localisation must remain three bilingual pairs")
    keys = {language: set() for language in ("english", "korean")}
    for relative, data in locales.items():
        language = Path(relative).parts[1]
        require(data.startswith(b"\xef\xbb\xbf" + f"l_{language}:".encode()), f"civic localisation BOM/header changed: {relative}")
        found = re.findall(r"(?m)^\s+([A-Za-z0-9_.-]+):\d*\s", data.decode("utf-8-sig"))
        require(len(found) == len(set(found)) and not keys[language] & set(found), f"duplicate civic localisation: {relative}")
        keys[language].update(found)
    require(keys["english"] == keys["korean"], "civic bilingual key sets differ")
    focuses = focus_blocks(documents[FOCUS_PATH])
    ideas = named(one(one(documents[CIVIC_IDEAS], "ideas"), "country"))
    decisions = civic_flat_decisions(documents[CIVIC_DECISIONS])
    required = set(CIVIC_FOCUS_IDS) | set(ideas) | set(decisions) | {"HOK_KOR_civic_balance", "HOK_KOR_procurement_integrity"}
    required |= {identifier + "_desc" for identifier in required}
    require(required <= keys["english"], f"civic missing definition descriptions: {sorted(required - keys['english'])}")
    sprites = {}
    for path in effective_files("interface", "*.gfx"):
        text = path.read_bytes().decode("utf-8-sig")
        for match in re.finditer(r'\bname\s*=\s*"?([A-Za-z0-9_]+)"?', mask_comments(text)):
            sprites[match.group(1)] = path
    consumed = {scalar(focuses[identifier], "icon") for identifier in CIVIC_FOCUS_IDS}
    consumed |= {"GFX_idea_" + scalar(idea, "picture") for idea in ideas.values()}
    consumed |= {scalar(decision, "icon") for decision in decisions.values()}
    for relative in (CIVIC_GUI, CIVIC_INLAY):
        consumed |= {entry.value for entry in walk(documents[relative])
                     if entry.key.lower() in ("spritetype", "quadtexturesprite") and isinstance(entry.value, str)}
    require(consumed <= sprites.keys(), f"unresolved civic sprite: {sorted(consumed - sprites.keys())}")
    selected_sprites = {}
    for relative, block in documents.items():
        if relative.endswith(".gfx"):
            for sprite in children(block, "spriteTypes"):
                for entry in sprite:
                    require(isinstance(entry.value, tuple), "civic invalid sprite registration")
                    identifier = scalar(entry.value, "name")
                    require(identifier not in selected_sprites, "civic duplicate sprite ID")
                    selected_sprites[identifier] = entry.value
                    for item in walk(entry.value):
                        if item.key.lower() in ("texturefile", "animationmaskfile", "animationtexturefile"):
                            texture = Path(item.value)
                            require(any((base / texture).is_file() for base in (ROOT, RT56_ROOT, VANILLA_ROOT)),
                                    f"missing civic presentation dependency: {identifier}/{texture}")
                        if item.key.lower() == "effectfile":
                            # The target vanilla registry uses the historical .lua effect key with a physical .shader provider.
                            provider = {SHINE_EFFECT: "interface/goals_shine.gfx",
                                        "gfx/FX/buttonstate_nodowneffect.lua": "interface/core.gfx"}
                            require(item.value in provider
                                    and (VANILLA_ROOT / Path(item.value).with_suffix(".shader")).is_file()
                                    and item.value in mask_comments((VANILLA_ROOT / provider[item.value]).read_text(encoding="utf-8-sig")),
                                    "civic shine effect differs from the target vanilla registration/provider")
                        if item.key.lower() == "animationtexturefile":
                            require(item.value == SHINE_OVERLAY, "civic shine must use the host/vanilla shared overlay")
    for relative, data in payloads.items():
        if relative.endswith(".dds"):
            require(data[:4] == b"DDS " and len(data) >= 128 and struct.unpack("<I", data[4:8])[0] == 124,
                    f"invalid civic DDS header: {relative}")
    for relative in (CIVIC_INLAY, "common/scripted_localisation/HOK_KOR_civic_influence_scripted_loc.txt", CIVIC_GUI):
        for entry in walk(documents[relative]):
            if entry.key in ("localization_key", "buttonText", "context_aware_text", "context_aware_tooltip") and isinstance(entry.value, str) and entry.value.startswith("HOK_KOR_"):
                require(entry.value in keys["english"], f"unresolved civic UI localisation: {entry.value}")


