#20261203_kpopmodder: Preserve check_korean_focus_update reference closure in the legacy public namespace.
def check_reference_closure(focuses: dict[str, Block], added: set[str], ideas: dict[str, Block], decisions: dict[str, Block], categories: dict[str, Block], events: dict[str, Block], relation: dict[str, Block], blocks: list[Block]) -> None:
    locales = {locale: localisation_keys(ROOT, locale) for locale in ("english", "korean")}
    required_loc = set(added) | set(ideas) | set(decisions) | set(categories)
    required_loc |= {identifier + "_desc" for identifier in required_loc}
    for entry in (item for block in blocks for item in walk(block)):
        if entry.key in ("custom_effect_tooltip", "custom_modifier_tooltip") and isinstance(entry.value, str):
            required_loc.add(entry.value)
        if entry.key in ("title", "desc", "name") and isinstance(entry.value, str) and entry.value.startswith(PREFIX + "democratic_expansion."):
            required_loc.add(entry.value)
        targets = {"has_completed_focus": focuses, "relative_position_id": focuses, "unlock_decision_tooltip": decisions,
                   "add_idea": ideas, "remove_idea": ideas, "has_idea": ideas, "add_ideas": ideas, "idea": ideas}
        if entry.key in targets and isinstance(entry.value, str) and entry.value.startswith(PREFIX):
            require(entry.value in targets[entry.key], f"unresolved {entry.key}: {entry.value}")
        if entry.key == "country_event" and isinstance(entry.value, tuple):
            identifier = scalar(entry.value, "id")
            if identifier.startswith(PREFIX):
                require(identifier in events, f"unresolved new event: {identifier}")
        if entry.key in ("add_relation_modifier", "remove_relation_modifier") and isinstance(entry.value, tuple):
            require(scalar(entry.value, "modifier") in relation, "unresolved bilateral relation modifier")
    for locale, keys in locales.items():
        require(not required_loc - keys, f"missing {locale} expansion strings: {sorted(required_loc - keys)}")
    for part in ("democratic_expansion", "expansion_navigation", "industry_expansion", "military_expansion"):
        payloads = []
        for locale in ("english", "korean"):
            path = ROOT / f"localisation/{locale}/HOK_KOR_{part}_l_{locale}.yml"
            #20261107_kpopmodder: Compare paired historical text after the exact state-split projection.
            raw = read_check_payload(path)
            require(raw.startswith(b"\xef\xbb\xbf"), f"new localisation lacks BOM: {path}")
            lines = raw.decode("utf-8-sig").splitlines()
            require(lines[0].strip() == f"l_{locale}:", f"new localisation header changed: {path}")
            #20261020_kpopmodder: Preserve the original paired-body contract beneath the exact pinned English translation.
            historical = remove_english_translation(path.relative_to(ROOT).as_posix(), raw)
            payloads.append(historical.decode("utf-8-sig").splitlines()[1:])
        require(payloads[0] == payloads[1], f"paired HOK Korean text diverges: {part}")
    required_sprites = {scalar(focuses[identifier], "icon") for identifier in added}
    required_sprites |= {scalar(event, "picture") for event in events.values()}
    required_sprites |= {"GFX_idea_" + scalar(idea, "picture") for idea in ideas.values()}
    # Vanilla SWE.txt uses decision_generic_construction; other decisions use generic_* suffixes.
    decision_icons = {scalar(decision, "icon") for decision in decisions.values()}
    required_sprites |= {("GFX_" if icon.startswith("decision_") else "GFX_decision_") + icon for icon in decision_icons}
    required_sprites |= {"GFX_decision_category_" + scalar(category, "icon") for category in categories.values()}
    # [2026-09-22]_kpopmodder: Inspect referenced sprite blocks, not unrelated host UI roots with upstream brace defects.
    sprites: dict[str, Block] = {}
    sprite_start = re.compile(r"(?mi)^[ \t]*spriteType\s*=\s*\{")
    for path in effective_files("interface", "*.gfx"):
        text = path.read_bytes().decode("utf-8-sig")
        clean = mask_comments(text)
        if not any(identifier in clean for identifier in required_sprites):
            continue
        for match in sprite_start.finditer(clean):
            opening = clean.find("{", match.start(), match.end())
            end = matching_brace(text, opening)
            parsed = parse(text[match.start():end])
            require(len(parsed) == 1 and isinstance(parsed[0].value, tuple), f"invalid referenced sprite block in {path}")
            block = parsed[0].value
            identifier = scalar(block, "name")
            if identifier in required_sprites:
                sprites[identifier] = block
    for sprite in required_sprites:
        require(sprite in sprites, f"missing expansion sprite: {sprite}")
        textures = [entry.value for entry in sprites[sprite] if entry.key.lower() == "texturefile"]
        require(bool(textures), f"sprite lacks texture: {sprite}")
        for texture in textures:
            require(any((root / texture).is_file() for root in (ROOT, RT56_ROOT, VANILLA_ROOT)), f"sprite texture missing: {sprite}/{texture}")
    tech_ids, categories_used = set(), set()
    for path in effective_files("common/technologies"):
        for technology in children(read(path), "technologies"):
            for entry in technology:
                if isinstance(entry.value, tuple):
                    tech_ids.add(entry.key)
                    for category_block in children(entry.value, "categories"):
                        categories_used.update(item.key for item in category_block)
    wanted_mios = {entry.key[4:] for identifier in added for entry in walk(focuses[identifier]) if entry.key.startswith("mio:")}
    mio_ids = set()
    for path in effective_files("common/military_industrial_organization/organizations"):
        text = path.read_bytes().decode("utf-8-sig")
        if any(identifier in mask_comments(text) for identifier in wanted_mios):
            mio_ids.update(entry.key for entry in read(path) if isinstance(entry.value, tuple))
    for identifier in added:
        for entry in walk(focuses[identifier]):
            if entry.key == "technology":
                require(entry.value in tech_ids, f"missing current technology: {identifier}/{entry.value}")
            elif entry.key == "category":
                require(entry.value in categories_used, f"unused current technology category: {identifier}/{entry.value}")
            elif entry.key == "set_technology" and isinstance(entry.value, tuple):
                require(all(item.key == "popup" or item.key in tech_ids for item in entry.value), f"missing granted technology: {identifier}")
            elif entry.key.startswith("mio:"):
                require(entry.key[4:] in mio_ids, f"missing current MIO: {identifier}/{entry.key}")


