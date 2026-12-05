#20261203_kpopmodder: Preserve check_korean_second_wave asset contract in the legacy public namespace.
def exact_case(relative: str, inventory: set[str]) -> None:
    require(relative in inventory, f"missing or case-mismatched local HOK asset: {relative}")
    require(not Path(relative).is_absolute() and ".." not in Path(relative).parts and "\\" not in relative, f"unsafe asset reference: {relative}")


def check_assets(groups: dict[str, dict[str, Block]], added: set[str], payloads: dict[str, bytes] | None = None) -> None:
    historical_assets = {Path(path).as_posix() for path in SECOND_WAVE_ASSET_PATHS}
    material_assets = set(material_cycle_lock()["runtime_assets"])
    require(len(historical_assets) == 231 and material_assets == set(MATERIAL_SPRITES.values())
            and not historical_assets & material_assets, "expected 231 historical and three material-cycle DDS payloads")
    assets = historical_assets | material_assets
    disk_paths = {path.relative_to(ROOT).as_posix() for base in ("goals", "ideas", "decisions")
                  for path in (ROOT / "gfx/interface" / base / "HOK_KOR").rglob("*.dds")}
    supplied = {relative: (ROOT / relative).read_bytes() for relative in assets} if payloads is None else payloads
    require(set(supplied) == assets, "missing or extra second-wave DDS payload")
    records = {**second_wave_lock()["runtime_assets"], **material_cycle_lock()["runtime_assets"]}
    category_textures = {scalar(groups["sprite"][scalar(block, "icon")], "texturefile") for block in groups["category"].values()}
    for relative, data in supplied.items():
        #20261205_kpopmodder: Retain the original icon contract after proving the exact selected manpower-art successor.
        from upstream_ideological_update import historical_bytes as ideological_historical
        data = ideological_historical(relative, data)
        exact_case(relative, disk_paths)
        require(hashlib.sha256(data).hexdigest().upper() == records[relative]["sha256"].upper(), f"DDS source hash changed: {relative}")
        dimensions = ((100, 88) if "/goals/" in relative else (60, 68) if "/ideas/" in relative
                      else (51, 40) if relative in category_textures else (32, 32))
        require(data[:4] == b"DDS " and len(data) >= 128, f"invalid DDS header: {relative}")
        header = struct.unpack("<31I", data[4:128])
        require(header[0] == 124 and (header[3], header[2]) == dimensions
                and header[18:26] == (32, 65, 0, 32, 0x00FF0000, 0x0000FF00, 0x000000FF, 0xFF000000)
                and header[6] in (0, 1) and len(data) == 128 + dimensions[0] * dimensions[1] * 4,
                f"DDS dimensions/BGRA/alpha/frame contract changed: {relative}")
    sprites = groups["sprite"]
    consumed = {scalar(groups["focus"][identifier], "icon") for identifier in added}
    consumed |= {"GFX_idea_" + scalar(block, "picture") for block in groups["idea"].values()}
    consumed |= {scalar(block, "icon") for kind in ("decision", "category", "dynamic") for block in groups[kind].values()}
    require(consumed <= sprites.keys(), f"unresolved HOK sprite consumer: {sorted(consumed - sprites.keys())}")
    require(sprites.keys() == consumed | {scalar(groups["focus"][identifier], "icon") + "_shine" for identifier in added}, "unconsumed or missing second-wave sprite")
    require({scalar(block, "texturefile") for block in sprites.values()} == assets, "DDS consumer coverage differs")
    for identifier, block in sprites.items():
        texture = scalar(block, "texturefile")
        exact_case(texture, assets)
        for entry in walk(block):
            if entry.key.lower() in ("texturefile", "animationmaskfile"):
                require(entry.value == texture, f"HOK sprite/mask does not use its local image: {identifier}")
            elif entry.key.lower() == "animationtexturefile":
                require(entry.value == SHINE_OVERLAY, f"unreviewed shared overlay: {identifier}")
            elif entry.key.lower() == "effectfile":
                require(entry.value == SHINE_EFFECT, f"unreviewed shine effect: {identifier}")
        if identifier.endswith("_shine"):
            require(len(children(block, "animation")) == 2, f"shine animation count changed: {identifier}")
    # [2026-09-23]_kpopmodder: Check physical registries independently of the selected source allowlist.
    declarations = re.compile(r'\bname\s*=\s*"?([A-Za-z0-9_]+)"?')
    selected = {Path(path).as_posix() for path in SECOND_WAVE_SPRITE_PATHS} | {MATERIAL_GFX_PATH}
    for root in (ROOT, RT56_ROOT, VANILLA_ROOT):
        for path in (root / "interface").rglob("*.gfx"):
            if root == ROOT and path.relative_to(root).as_posix() in selected:
                continue
            found = set(declarations.findall(mask_comments(path.read_bytes().decode("utf-8-sig"))))
            require(not found & sprites.keys(), f"new sprite IDs collide in {path}: {sorted(found & sprites.keys())}")
    require(hashlib.sha256((VANILLA_ROOT / SHINE_OVERLAY).read_bytes()).hexdigest().upper() == OVERLAY_HASH, "vanilla shared overlay source drift")
    require(not (ROOT / DONOR_OVERLAY).exists(), "unapproved local vanilla overlay copy")


