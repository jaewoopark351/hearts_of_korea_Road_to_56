#20261203_kpopmodder: Preserve build_korean_assets payload validation in the legacy public namespace.
def verify_voice_output(data: bytes) -> None:
    text = data.decode("utf-8-sig").replace("\r\n", "\n")
    for identifier in VOICE_EFFECT_IDS | VOICE_SOUND_IDS:
        count = len(
            re.findall(
                rf'\bname[ \t]*=[ \t]*"{re.escape(identifier)}"',
                text,
            )
        )
        if count != 1:
            raise ValueError(f"merged voice registry defines {identifier!r} {count} times")

    file_refs = {
        Path("sound") / match
        for match in re.findall(r'file[ \t]*=[ \t]*"(kor/[^"]+\.wav)"', text)
    }
    if file_refs != set(VOICE_WAV_HASHES):
        missing = sorted(set(VOICE_WAV_HASHES) - file_refs)
        extra = sorted(file_refs - set(VOICE_WAV_HASHES))
        raise ValueError(f"merged voice WAV set changed: missing={missing}, extra={extra}")
    if 'file = "kor/kor_Idle_006.wav"' in text:
        raise ValueError("merged voice registry still references RT56-only Idle_006 payload")
    if 'file = "kor/kor_Neutral_005.wav"' in text:
        raise ValueError("merged voice registry still references RT56-only Neutral_005 payload")
    if "kor_Positive_005" not in text:
        raise ValueError("merged voice registry omits HOK Positive_005")


def verify_plane_outputs(outputs: dict[Path, bytes]) -> None:
    mesh_text = outputs[MESH_REGISTRY].decode("utf-8-sig").replace("\r\n", "\n")
    entity_text = outputs[ENTITY_REGISTRY].decode("utf-8-sig").replace("\r\n", "\n")
    graphic_text = outputs[GRAPHIC_DB].decode("utf-8-sig").replace("\r\n", "\n")
    for old, new in MESH_IDS.items():
        if f'name = "{new}"' not in mesh_text or f'name = "{old}"' in mesh_text:
            raise ValueError(f"HOK mesh migration is incomplete: {old} -> {new}")
        if f'pdxmesh = "{new}"' not in entity_text:
            raise ValueError(f"HOK entity does not consume compatibility mesh {new}")
    for old, new in ENTITY_IDS.items():
        if f'name = "{new}"' not in entity_text or f'name = "{old}"' in entity_text:
            raise ValueError(f"HOK entity migration is incomplete: {old} -> {new}")
        if new not in graphic_text:
            raise ValueError(f"HOK graphic database does not consume {new}")
    medium_start, medium_end = named_block_span(
        entity_text, "entity", "hok_rt56_KOR_medium_plane_entity"
    )
    named_block_span(entity_text[medium_start:medium_end], "state", "supply")
    if "supersonic_fighter_equipment_1" in graphic_text:
        raise ValueError("removed supersonic equipment ID remains in HOK graphic database")


