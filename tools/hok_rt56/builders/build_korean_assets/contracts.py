#20261203_kpopmodder: Preserve build_korean_assets contracts in the legacy public namespace.
#!/usr/bin/env python3
"""Build the HOK-first Korean sound and basic-aircraft asset layer.

Binary payloads are copied byte-for-byte from the pinned HOK donor.  Logical
registries remain single-owner: the Korean voice registry shadows RT56 at the
same virtual path, while the three HOK aircraft meshes/entities use new
compatibility IDs instead of redefining RT56's KOR IDs.
"""

from __future__ import annotations

import argparse
import hashlib
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
# [2026-09-22]_kpopmodder: Use the reviewed donor snapshot, excluding unrelated updates.
from source_snapshot import HOK_ROOT
RT56_ROOT = Path(
    r"C:\Program Files (x86)\Steam\steamapps\workshop\content\394360\820260968"
)
VANILLA_ROOT = Path(
    r"C:\Program Files (x86)\Steam\steamapps\common\Hearts of Iron IV"
)
LOCALISATION_ROOTS = (
    Path(r"C:\Program Files (x86)\Steam\steamapps\workshop\content\394360\2743487021"),
    Path(r"C:\Program Files (x86)\Steam\steamapps\workshop\content\394360\2769576030"),
)

DONOR_VOICE_REGISTRY = Path("sound/voice_korea.asset")
MERGED_VOICE_REGISTRY = Path("sound/r56_vo_Korean.asset")
MESH_REGISTRY = Path("gfx/entities/kor_planes.gfx")
ENTITY_REGISTRY = Path("gfx/entities/_HoK_units_planes.asset")
GRAPHIC_DB = Path("gfx/interface/equipmentdesigner/graphic_db/00_hok_plane_icons.txt")

VOICE_WAV_HASHES = {
    Path("sound/kor/kor_Idle_001.wav"): "EA99E7F94D80D2AF54A7CB75158845F576C33C905DA17A175179F064656A17E1",
    Path("sound/kor/kor_Idle_002.wav"): "2611BFF8210A00DB08AAC1083D9D4A7C0B93230182AB95BF1D0AF62BE7A86E6C",
    Path("sound/kor/kor_Idle_003.wav"): "E419F7D5B13CF8816261574A02BF6B390944CA88CEEC4DF93E3F9DC06B6C26C7",
    Path("sound/kor/kor_Idle_004.wav"): "423A9FFAAA30585346A1B4B628D227C37F9DD2EEEB200B79E9DADC135E215A1E",
    Path("sound/kor/kor_Idle_005.wav"): "E1B18119F7AB40F687518D61650BCBE70A15D6559EBA7BE309C3F00F15653442",
    Path("sound/kor/kor_Neutral_001.wav"): "9BCB5BD3107BC9741B2E033144E950E5AA22C8B902888771DE9EDE641182CDD1",
    Path("sound/kor/kor_Neutral_002.wav"): "0FE926756A983D9D32DB2F9486E9EF027C653172AAC199B3860BDF06603CAA33",
    Path("sound/kor/kor_Neutral_003.wav"): "C1659158694629BFA3B7408EDB4CD9160C42E4B5BFA54876BCF2816FA92D4F21",
    Path("sound/kor/kor_Neutral_004.wav"): "3F5DB06C0D43AD2E13070030A36012CC85DF428B861A15FF605D4E3C9C030AF9",
    Path("sound/kor/kor_Positive_001.wav"): "C32C773E24A7CBD5275675E9E70233310D5414DA99AECE8AB1DE3D5CF699FCDC",
    Path("sound/kor/kor_Positive_002.wav"): "CF15D8D741F3AD291CC76262F0CBF1835F817D1225AEAB26A1BEE2F1776E47D1",
    Path("sound/kor/kor_Positive_003.wav"): "C4BB33E674E6143C0B05AD4B6B5D2301AA4ADCE7EE25532E0EFBF1AD836392CC",
    Path("sound/kor/kor_Positive_004.wav"): "42AD6F6600E743FB55FC9A908EB6D2D92BED03756FB86F5A71459D66FB6F60AE",
    Path("sound/kor/kor_Positive_005.wav"): "6D00A237DE485634AEBD9B921DB82FC7611E7D0FAE0D03973039D562FD6F350B",
    Path("sound/kor/kor_Retreat_001.wav"): "2409B58C4A156E404D4A6066B2F5AB0F71C083C1EF2C4DB5A2EBACE9E66CF848",
    Path("sound/kor/kor_Retreat_002.wav"): "055C0F776D75EF220DFFCDC2D76436D85337BA2E81513D7F3F72DF7931E909A4",
    Path("sound/kor/kor_Retreat_003.wav"): "8EB7CBFD7AF83AC9A19BDCD5A23A838E87F861508EAE866750A766752056732B",
    Path("sound/kor/kor_Retreat_004.wav"): "72DCBC970CEA5CCDADE4E344BDA64A513C6717D96A0C0D0F1DFFE867E0F42A32",
}

PLANE_PAYLOAD_HASHES = {
    Path("gfx/models/units/planes/KOR_plane_heavy.mesh"): "801091369F40E139485DE0B19DA8C3052382F12A6CD5F04532BE8450BCFA181C",
    Path("gfx/models/units/planes/KOR_plane_heavy_diffuse.dds"): "928261DC72768191D4C8DBDDBC6086B788ADDD23B837F2485D4F90479BD3EE22",
    Path("gfx/models/units/planes/KOR_plane_heavy_normal.dds"): "93C2BEF24FA914F0A41B62F7E1774C55BAE70C3354EB92C318FCFCE0DDE5BFBA",
    Path("gfx/models/units/planes/KOR_plane_heavy_specular.dds"): "21A8237B71623BED37FC5E90127067BD77916A29094F3286EF8B8A17433F92B9",
    Path("gfx/models/units/planes/KOR_plane_light.mesh"): "4C9B8E03E258F3F686F8DAC0E40CBF4F12F26B7FC12001BD67E113178C31EDBD",
    Path("gfx/models/units/planes/KOR_plane_light_diffuse.dds"): "549C0347462CD950661C33A7698ADF4AC007841F0C38369B09912ABED02C5DEE",
    Path("gfx/models/units/planes/KOR_plane_light_normal.dds"): "76461891ECB63039C0D00157863295DDACB6D2882BD304C9B373906B0449C204",
    Path("gfx/models/units/planes/KOR_plane_light_specular.dds"): "AEBEA2814F0D9ADE66B3CEDA1DBBFF3C14470859CFE71AA4246C4D990E2125A5",
    Path("gfx/models/units/planes/KOR_plane_medium.mesh"): "630006DC33C56A090E4A1D65FAD5C17E5D69957EE29D47DFFBA944E324CFBAF2",
    Path("gfx/models/units/planes/KOR_plane_medium_diffuse.dds"): "F8468B21D0B8974964A42428D3D73A7ECB3DD78AF25A448BE5A858DD68E4C74C",
    Path("gfx/models/units/planes/KOR_plane_medium_normal.dds"): "CDEF99A8684C0EAD2A2DD31A2BC40103CEF8A60E5C1B3309EB46D05AACA2FADE",
    Path("gfx/models/units/planes/KOR_plane_medium_specular.dds"): "DED9AA9FB735A8B7BDFE1ACCD6C7C501E3CFF079A29CFFAC6C923B80FB1799D7",
}

SOURCE_HASHES = {
    HOK_ROOT / DONOR_VOICE_REGISTRY:
        "41837D11DAAC2369529C4BEAED29E1E44DBA66DD455016F12B8972B810E4389C",
    RT56_ROOT / MERGED_VOICE_REGISTRY:
        "F74123EFFA722D1111A1FA23CA3B921B55D4650A41ADE667ACDCD72E65565827",
    HOK_ROOT / MESH_REGISTRY:
        "4F344CCA7D5E7532E1209010E0974F3A532321A3D2110AAAA02AD122419B30C6",
    HOK_ROOT / ENTITY_REGISTRY:
        "90C1A5568C87404D3FF08360AF969651E3296066CF9F22E73ECA5942707E31BB",
    HOK_ROOT / GRAPHIC_DB:
        "E3E61E2EB055DCE0C1167AFFD77BD3158D79F8BACB889D86F8BA88E4525E3AAE",
    RT56_ROOT / "gfx/entities/r56_meshes_planes.gfx":
        "B6B1497E725F5BE137D938590560E451C31E93DA9360DC90A7175DE6201B48CB",
    RT56_ROOT / "gfx/entities/units_planes.asset":
        "3ACB570BF844D5F36DB36AB8D07DB6D9B067DA44C072A5BAFFBD8E370CB08A8B",
}
SOURCE_HASHES.update({HOK_ROOT / path: digest for path, digest in VOICE_WAV_HASHES.items()})
SOURCE_HASHES.update({HOK_ROOT / path: digest for path, digest in PLANE_PAYLOAD_HASHES.items()})

MESH_IDS = {
    "KOR_plane_light_mesh": "hok_rt56_KOR_plane_light_mesh",
    "KOR_plane_medium_mesh": "hok_rt56_KOR_plane_medium_mesh",
    "KOR_plane_heavy_mesh": "hok_rt56_KOR_plane_heavy_mesh",
}

ENTITY_IDS = {
    "KOR_light_plane_entity": "hok_rt56_KOR_light_plane_entity",
    "KOR_medium_plane_entity": "hok_rt56_KOR_medium_plane_entity",
    "KOR_heavy_plane_entity": "hok_rt56_KOR_heavy_plane_entity",
}

VOICE_EFFECT_IDS = {
    "KOR_infantry_idle",
    "KOR_infantry_neutral_combat",
    "KOR_infantry_positive_combat",
    "KOR_infantry_retreat",
    "KOR_infantry_move_out",
}

VOICE_SOUND_IDS = {
    *(f"kor_Idle_{index:03d}" for index in range(1, 16)),
    *(f"kor_Neutral_{index:03d}" for index in range(1, 5)),
    *(f"kor_Positive_{index:03d}" for index in range(1, 6)),
    *(f"kor_Retreat_{index:03d}" for index in range(1, 5)),
}

ACCEPTED_PRIOR_OUTPUT_HASHES = {
    MESH_REGISTRY: "C1ABE4168176562886EA4924D356272838F467548B4A6929D2D5974F1326BA93",
    ENTITY_REGISTRY: "11869B21E1F40701BE5DC32561554AD8E37AEC03D48398758269EE2FB986BD31",
    GRAPHIC_DB: "85C49967B2436E75B1C9C5EF0EFC8952FC7E3082CA1575570693659B3500A000",
}


