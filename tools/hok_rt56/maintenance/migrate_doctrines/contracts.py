#20261203_kpopmodder: Preserve migrate_doctrines contracts in the legacy public namespace.
#!/usr/bin/env python3
"""Migrate HOK country-history technologies to the pinned HOI4/RT56 schema.

The five outputs remain HOK-owned country histories.  Their doctrine-only
delta and KOR's retired transport-plane unlock cleanup are generated from the
pinned donor files and checked against current vanilla/RT56 definitions before
being written.
"""

from __future__ import annotations

import argparse
import hashlib
import re
from pathlib import Path


COMPAT_ROOT = Path(__file__).resolve().parents[1]
# [2026-09-22]_kpopmodder: Use the reviewed donor snapshot, excluding unrelated updates.
from source_snapshot import HOK_ROOT
RT56_ROOT = Path(
    r"C:\Program Files (x86)\Steam\steamapps\workshop\content\394360\820260968"
)
VANILLA_ROOT = Path(
    r"C:\Program Files (x86)\Steam\steamapps\common\Hearts of Iron IV"
)

COUNTRY_FILES = (
    Path("history/countries/KOR - Korea.txt"),
    Path("history/countries/KCH - Korean China.txt"),
    Path("history/countries/KJP - Korean Japan.txt"),
    Path("history/countries/RKY - Ryukyu.txt"),
    Path("history/countries/TWN - Taiwan.txt"),
)

EXPECTED_SHA256 = {
    HOK_ROOT / "history/countries/KOR - Korea.txt":
        "5E31EA03F90C7FFF687627668EF893C8DCD4377442928078199E5A9E83C73DD0",
    HOK_ROOT / "history/countries/KCH - Korean China.txt":
        "930B15B3687BE9098E776BBBE87F9A28BB89CF099E68181E5A3ADF5A17AD69A8",
    HOK_ROOT / "history/countries/KJP - Korean Japan.txt":
        "34A0B87BF2247A66384CE2B4A1D984A6FD8D4499516D8F67985EA333606FA8D9",
    HOK_ROOT / "history/countries/RKY - Ryukyu.txt":
        "AB91A9FF26D892CACF92837D65CBEC096B31E3D288ED27B6500CECC5A5B5C230",
    HOK_ROOT / "history/countries/TWN - Taiwan.txt":
        "0E1C43295F72F039C2E54743189CAB007282DDC86BDE1ED3AC6FB24D3ADD6A8F",
    VANILLA_ROOT / "history/countries/GER - Germany.txt":
        "5E903C2B485B48D8BBA38ADBE0B6FD5CADC868DF4A575D526A1EF2DAC4AB66D7",
    RT56_ROOT / "history/countries/GER - Germany.txt":
        "563BBCD053E90E193DD30A9D1BF515609E2E260451E911AA81D3A1012F074101",
    VANILLA_ROOT / "common/doctrines/grand_doctrines/land_grand_doctrines.txt":
        "CD81A877366C582F096422320CD7FCF9FB259AFCC8D45D3DBB887B37792B329D",
    # [2026-09-22]_kpopmodder: Re-pin 1.19.3 reference; active new_convoy_raiding ID remains valid.
    VANILLA_ROOT / "common/doctrines/grand_doctrines/sea_grand_doctrines.txt":
        "110FDEAD1B621C4C54B54E58D9A78EF40A1EF4113A976FD3F6680E7A5BE0B5CF",
    VANILLA_ROOT / "common/doctrines/grand_doctrines/air_grand_doctrines.txt":
        "C06B6B1AD7C9B67D9F55B70FA9A26A9BA5830956D50EC94F33817755BAACE5A2",
    RT56_ROOT / "common/doctrines/subdoctrines/land/infantry_subdoctrines.txt":
        "CE92B913F15D9A0882B943E21FDD837BD08FACD7F1A9BD7D01AA7801DFA4972F",
    RT56_ROOT / "common/doctrines/subdoctrines/land/operations_subdoctrines.txt":
        "0A9E90E63A2EEE53326AB43A94D65FC5721FB5A6F0B6731894678130AF68AFBA",
    RT56_ROOT / "common/doctrines/subdoctrines/land/combat_support_subdoctrines.txt":
        "5804594751D9E256C628A364882ED2E4DB69C77717444F800D1CFD961B995F19",
    RT56_ROOT / "common/technologies/bba_air_techs.txt":
        "553D20A00D9BEA05C995D66438263AAA6ABB65121500C4D3FA9610A856309E57",
    RT56_ROOT / "common/technologies/air_techs.txt":
        "37E7575F4ED8380CD5D874AB133E073562868A5999F9C1B39D7A60375059A8A6",
    RT56_ROOT / "common/units/equipment/quad_engine_airframe.txt":
        "00F0B134D3CDB1EE451702A6213AF9ABF2E9AE6A6E204ABA2B332A231FA7FEA4",
    VANILLA_ROOT / "common/doctrines/subdoctrines/air/air_fighter_aircraft_subdoctrines.txt":
        "CDC9D22A4DC3DFD7501AB0A8253DDB9AE37CEFC5769C7D14727915C0A3B20BC8",
    VANILLA_ROOT / "common/doctrines/subdoctrines/air/air_strike_aircraft_subdoctrines.txt":
        "9B74B2BC87BE02798DB035FDF6C3AE107BA870007FB241E386A36CA50F6F815F",
}

MOBILE_ROOTS = (
    "set_grand_doctrine = new_mobile_warfare\n"
    "set_grand_doctrine = new_convoy_raiding\n"
    "set_grand_doctrine = new_battlefield_support"
)

KOR_ROOTS = (
    "set_grand_doctrine = superior_firepower\n"
    "set_grand_doctrine = new_convoy_raiding\n"
    "set_grand_doctrine = new_battlefield_support"
)

# This is the current vanilla GER 1939 conversion of the same legacy
# mobile-warfare / dive-bombing progression inherited by the four HOK tags.
MOBILE_1939_PROGRESS = (
    "\tset_grand_doctrine = new_mobile_warfare\n"
    "\tset_grand_doctrine = new_convoy_raiding\n"
    "\tset_grand_doctrine = new_battlefield_support\n"
    "\tset_sub_doctrine = mobile_infantry\n"
    "\tadd_mastery = {\n"
    "\t\tamount = 200\n"
    "\t\tsub_doctrine = mobile_infantry\n"
    "\t}\n"
    "\tset_sub_doctrine = mission_type_tactics\n"
    "\tadd_mastery = {\n"
    "\t\tamount = 100\n"
    "\t\tsub_doctrine = mission_type_tactics\n"
    "\t}\n"
    "\tset_sub_doctrine = mobile_recon_and_assault\n"
    "\tadd_mastery = {\n"
    "\t\tamount = 150\n"
    "\t\tsub_doctrine = mobile_recon_and_assault\n"
    "\t}\n"
    "\tset_sub_doctrine = air_subdoctrine_tactical_flexibility\n"
    "\tadd_mastery = {\n"
    "\t\tamount = 100\n"
    "\t\tsub_doctrine = air_subdoctrine_tactical_flexibility\n"
    "\t}\n"
    "\tset_sub_doctrine = air_subdoctrine_dive_bombers\n"
    "\tadd_mastery = {\n"
    "\t\tamount = 50\n"
    "\t\tsub_doctrine = air_subdoctrine_dive_bombers\n"
    "\t}"
)

LEGACY_TECH_IDS = {
    "superior_firepower",
    "mobile_warfare",
    "trade_interdiction",
    "formation_flying",
    "delay",
    "elastic_defence",
    "armored_spearhead",
    "schwerpunk",
    "blitzkrieg",
    "convoy_interdiction_ti",
    "unrestricted_submarine_warfare",
    "raider_patrols",
    "dive_bombing",
    "direct_ground_support",
}

RETIRED_RT56_TRANSPORT_TECH_IDS = {
    "bba_early_transport_plane",
    "early_transport_plane",
}

# The first port already generated KOR history with the doctrine migration.
# Only that exact prior output is a valid in-place input for this follow-up.
ACCEPTED_PRIOR_OUTPUT_SHA256 = {
    Path("history/countries/KOR - Korea.txt"):
        "C4FE10100779AFC9A28148A5105099A22A0016F1AB64DFF2AA063B214CA31813",
}


