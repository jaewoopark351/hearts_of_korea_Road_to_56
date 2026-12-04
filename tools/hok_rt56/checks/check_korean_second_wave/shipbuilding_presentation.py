#20261203_kpopmodder: Preserve check_korean_second_wave shipbuilding presentation in the legacy public namespace.
def check_shipbuilding_presentation(payloads: dict[str, bytes], documents: dict[str, Block]) -> None:
    required_keys = {SHIPBUILDING_DECISION, SHIPBUILDING_DECISION + "_desc",
                     SHIPBUILDING_SPIRIT, SHIPBUILDING_SPIRIT + "_desc"}
    for relative in SHIPBUILDING_LOCALES:
        entries = prose_entries(payloads[relative], relative)
        require({key for key, _, _ in entries} == required_keys and len(entries) == 4,
                f"shipbuilding four-key localisation closure changed: {relative}")
        require(all(version == "0" and value for _, version, value in entries),
                f"shipbuilding localisation version or nonempty text changed: {relative}")
        if relative.startswith("localisation/english/"):
            require(not any(re.search("[가-힣]", value.decode("utf-8")) for _, _, value in entries),
                    "shipbuilding English must contain translated English strings")
        else:
            require(payloads[relative] == read_shipbuilding_source(relative),
                    "shipbuilding Korean source text changed")
    registry = one(documents[SHIPBUILDING_GFX], "spriteTypes")
    require(len(registry) == 2 and all(entry.key.lower() == "spritetype" and isinstance(entry.value, tuple) for entry in registry),
            "shipbuilding must register exactly two sprites")
    sprites = {scalar(entry.value, "name"): entry.value for entry in registry}
    require(len(sprites) == 2 and set(sprites) == set(SHIPBUILDING_SPRITES), "shipbuilding sprite ID closure changed")
    disk_assets = {path.relative_to(ROOT).as_posix() for path in (ROOT / "gfx/interface").rglob("*.dds")}
    for identifier, texture in SHIPBUILDING_SPRITES.items():
        require(sprites[identifier] == parse(f'name = "{identifier}" texturefile = "{texture}"'),
                f"shipbuilding sprite must use its exact local texture: {identifier}")
        exact_case(texture, disk_assets)
        data = payloads[texture]
        require(data[:4] == b"DDS " and len(data) >= 128, f"shipbuilding invalid DDS: {texture}")
        header = struct.unpack("<31I", data[4:128])
        dimensions = (60, 68) if "/ideas/" in texture else (32, 32)
        require(header[0] == 124 and (header[3], header[2]) == dimensions
                and header[18:26] == (32, 65, 0, 32, 0x00FF0000, 0x0000FF00, 0x000000FF, 0xFF000000)
                and header[6] in (0, 1) and len(data) == 128 + dimensions[0] * dimensions[1] * 4,
                f"shipbuilding DDS dimensions, BGRA or single-frame contract changed: {texture}")
    declarations = re.compile(r'\bname\s*=\s*"?([A-Za-z0-9_]+)"?')
    for root in (ROOT, RT56_ROOT, VANILLA_ROOT):
        for path in (root / "interface").rglob("*.gfx"):
            if root == ROOT and path.relative_to(root).as_posix() == SHIPBUILDING_GFX:
                continue
            found = set(declarations.findall(mask_comments(path.read_bytes().decode("utf-8-sig"))))
            require(not set(sprites) & found, f"shipbuilding sprite ID collision: {path}")


