#20261203_kpopmodder: Preserve check_korean_focus_update icon assets in the legacy public namespace.
def check_icon_assets(focuses: dict[str, Block], added: set[str], ideas: dict[str, Block]) -> None:
    # [2026-09-22]_kpopmodder: Require full consumer, DDS, registry and animation-reference closure.
    manifest = json.loads(ICON_MANIFEST.read_text(encoding="utf-8-sig"))
    textures: set[str] = set()
    expected_sprites: dict[str, str] = {}
    for kind, definitions, field, count, dimensions in (
        ("focuses", {identifier: focuses[identifier] for identifier in added}, "icon", 60, (100, 88)),
        ("ideas", ideas, "picture", 29, (60, 68)),
    ):
        rows = manifest[kind]
        require(len(rows) == count and {row["id"] for row in rows} == set(definitions), f"icon manifest {kind} coverage differs")
        for row in rows:
            identifier, reference, texture = row["id"], row["new_reference"], row["texture"]
            require(row["source_file"] == FOCUS_PATH if kind == "focuses" else row["source_file"] in IDEA_PATHS,
                    f"unexpected icon consumer source: {identifier}")
            require(scalar(definitions[identifier], field) == reference, f"wrong {field} mapping: {identifier}")
            directory = "goals" if kind == "focuses" else "ideas"
            require(texture.startswith(f"gfx/interface/{directory}/HOK_KOR/") and texture.endswith(".dds")
                    and ".." not in Path(texture).parts and "\\" not in texture, f"unsafe icon texture path: {texture}")
            require(texture not in textures, f"icon texture reused unexpectedly: {texture}")
            textures.add(texture)
            data = (ROOT / texture).read_bytes()
            require(hashlib.sha256(data).hexdigest() == row["sha256"].lower(), f"icon DDS hash differs: {texture}")
            require(len(data) >= 128 and data[:4] == b"DDS ", f"invalid DDS header: {texture}")
            header = struct.unpack("<31I", data[4:128])
            width, height = dimensions
            require(header[0] == 124 and (header[3], header[2]) == dimensions
                    and header[18:26] == (32, 65, 0, 32, 0x00FF0000, 0x0000FF00, 0x000000FF, 0xFF000000)
                    and header[6] in (0, 1) and len(data) == 128 + width * height * 4,
                    f"expected {width}x{height} BGRA32 alpha DDS: {texture}")
            sprite = reference if kind == "focuses" else "GFX_idea_" + reference
            require(sprite not in expected_sprites, f"icon sprite reused: {sprite}")
            expected_sprites[sprite] = texture
            if kind == "focuses":
                expected_sprites[sprite + "_shine"] = texture
    require(len(textures) == 89 and len(expected_sprites) == 149, "expected 89 textures and 149 icon sprites")
    sprites: dict[str, Block] = {}
    for relative, expected_count in zip(ICON_GFX_PATHS, (60, 60, 29)):
        registry = one(read(ROOT / relative), "spriteTypes")
        require(len(registry) == expected_count, f"unexpected sprite count: {relative}")
        for entry in registry:
            require(entry.key.lower() == "spritetype" and isinstance(entry.value, tuple), f"unexpected sprite registry entry: {relative}")
            identifier = scalar(entry.value, "name")
            require(identifier in expected_sprites and identifier not in sprites, f"unknown/duplicate imported sprite: {identifier}")
            sprites[identifier] = entry.value
    require(set(sprites) == set(expected_sprites), "imported sprite registry coverage differs")
    vanilla_shine = (VANILLA_ROOT / "interface/goals_shine.gfx").read_text(encoding="utf-8-sig")
    template_start = re.search(r'(?mi)^[ \t]*spriteType\s*=\s*\{\s*name\s*=\s*"GFX_focus_generic_electrification_shine"', vanilla_shine)
    require(template_start is not None, "missing target-version electrification shine template")
    opening = vanilla_shine.index("{", template_start.start(), template_start.end())
    template = parse(vanilla_shine[template_start.start():matching_brace(vanilla_shine, opening)])[0].value
    require(isinstance(template, tuple) and scalar(template, "effectFile") == SHINE_EFFECT, "target-version shared shine effect differs")
    for identifier, block in sprites.items():
        texture = expected_sprites[identifier]
        require(scalar(block, "texturefile") == texture, f"sprite texture mapping differs: {identifier}")
        if identifier.endswith("_shine"):
            # [2026-09-22]_kpopmodder: Vanilla registers buttonstate.lua as an effect ID, not a literal installed file.
            require(scalar(block, "effectFile") == SHINE_EFFECT, f"unreviewed shared shine effect: {identifier}")
            animations = children(block, "animation")
            require(len(animations) == 2, f"expected two shine animations: {identifier}")
            for animation in animations:
                require(scalar(animation, "animationmaskfile") == texture, f"shine mask is not the local icon DDS: {identifier}")
                require(scalar(animation, "animationtexturefile") == SHINE_OVERLAY
                        and (VANILLA_ROOT / SHINE_OVERLAY).is_file(), f"missing shared vanilla shine overlay: {identifier}")
        for entry in walk(block):
            if entry.key.lower() in ("texturefile", "animationmaskfile", "animationtexturefile", "effectfile"):
                allowed = {texture, SHINE_OVERLAY, SHINE_EFFECT} if identifier.endswith("_shine") else {texture}
                require(entry.value in allowed, f"unreviewed sprite dependency: {identifier}/{entry.value}")
    declarations = re.compile(r'\bname\s*=\s*"?([A-Za-z0-9_]+)"?')
    for root in (ROOT, RT56_ROOT, VANILLA_ROOT):
        for path in (root / "interface").rglob("*.gfx"):
            if root == ROOT and path.relative_to(root).as_posix() in ICON_GFX_PATHS:
                continue
            found = set(declarations.findall(mask_comments(path.read_bytes().decode("utf-8-sig"))))
            require(not found & sprites.keys(), f"imported sprite ID collides in {path}: {sorted(found & sprites.keys())}")
    source_equivalence(manifest)


