#20261203_kpopmodder: Preserve build_korean_assets input contracts in the legacy public namespace.
def verify_sources() -> None:
    errors = []
    for path, expected in SOURCE_HASHES.items():
        if not path.is_file():
            errors.append(f"missing source: {path}")
            continue
        actual = sha256(path)
        if actual != expected:
            errors.append(
                f"source drift: {path}\n  expected {expected}\n  actual   {actual}"
            )
    if errors:
        raise RuntimeError("\n".join(errors))


def verify_rt56_id_contract() -> str:
    mesh_text, _, _ = normalized_source(
        RT56_ROOT / "gfx/entities/r56_meshes_planes.gfx"
    )
    entity_text, _, _ = normalized_source(
        RT56_ROOT / "gfx/entities/units_planes.asset"
    )
    for old, new in MESH_IDS.items():
        named_block_span(mesh_text, "pdxmesh", old)
        if new in mesh_text or new in entity_text:
            raise ValueError(f"compatibility mesh ID already exists in RT56: {new}")
    for old, new in ENTITY_IDS.items():
        named_block_span(entity_text, "entity", old)
        if new in mesh_text or new in entity_text:
            raise ValueError(f"compatibility entity ID already exists in RT56: {new}")

    medium_start, medium_end = named_block_span(
        entity_text, "entity", "KOR_medium_plane_entity"
    )
    medium = entity_text[medium_start:medium_end]
    supply_start, supply_end = named_block_span(medium, "state", "supply")
    return medium[supply_start:supply_end]


def verify_namespaces_unoccupied() -> None:
    plane_ids = set(MESH_IDS.values()) | set(ENTITY_IDS.values())
    voice_ids = VOICE_SOUND_IDS | VOICE_EFFECT_IDS
    checks = [
        (RT56_ROOT, RT56_ROOT / "gfx", {".gfx", ".asset"}, plane_ids, set()),
        (
            ROOT,
            ROOT / "gfx",
            {".gfx", ".asset", ".txt"},
            plane_ids,
            {MESH_REGISTRY, ENTITY_REGISTRY, GRAPHIC_DB},
        ),
        (
            RT56_ROOT,
            RT56_ROOT / "sound",
            {".asset"},
            voice_ids,
            {MERGED_VOICE_REGISTRY},
        ),
        (
            ROOT,
            ROOT / "sound",
            {".asset"},
            voice_ids,
            {MERGED_VOICE_REGISTRY, DONOR_VOICE_REGISTRY},
        ),
        (VANILLA_ROOT, VANILLA_ROOT / "gfx", {".gfx", ".asset"}, plane_ids, set()),
        (VANILLA_ROOT, VANILLA_ROOT / "sound", {".asset"}, voice_ids, set()),
    ]
    for localisation_root in LOCALISATION_ROOTS:
        checks.extend(
            (
                (
                    localisation_root,
                    localisation_root / "gfx",
                    {".gfx", ".asset", ".txt"},
                    plane_ids,
                    set(),
                ),
                (
                    localisation_root,
                    localisation_root / "sound",
                    {".asset"},
                    voice_ids,
                    set(),
                ),
            )
        )

    for base, directory, suffixes, identifiers, excluded_relatives in checks:
        if not directory.is_dir():
            continue
        for path in directory.rglob("*"):
            if not path.is_file() or path.suffix.lower() not in suffixes:
                continue
            relative = path.relative_to(base)
            if relative in excluded_relatives:
                continue
            try:
                text = path.read_bytes().decode("utf-8-sig")
            except UnicodeDecodeError:
                continue
            for identifier in identifiers:
                if re.search(
                    rf'(?m)^[^#\r\n]*\bname[ \t]*=[ \t]*"{re.escape(identifier)}"',
                    text,
                ):
                    raise ValueError(
                        f"compatibility registry ID {identifier!r} already exists in {path}"
                    )


