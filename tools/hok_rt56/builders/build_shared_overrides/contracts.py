#20261203_kpopmodder: Preserve build_shared_overrides contracts in the legacy public namespace.
#!/usr/bin/env python3
"""Build audited HOK deltas for shared/global HOI4 databases.

The HOK donor and Road to 56/vanilla sources are immutable inputs.  This
builder deliberately emits only the HOK-owned records for accumulating
databases, and rebases unavoidable whole-file overrides on pinned current
host files.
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

EXPECTED_SHA256 = {
    HOK_ROOT / "common/countries/colors.txt":
        "D683D49FE16717D32004243D9A7DB10725BA048F4747F0BFB82769EC5CCED45A",
    HOK_ROOT / "common/countries/cosmetic.txt":
        "BB2D7E182094282A50E4E3F1A89EF65E88758D8CC5306251DFD9A729CABD74BC",
    HOK_ROOT / "common/names/00_names.txt":
        "1740DBAC9207B3711FC0D7F9EE5FCBCE2B9A27228BF88CA167AC149610B577AF",
    HOK_ROOT / "common/intelligence_agencies/00_intelligence_agencies.txt":
        "0F24DEF3E78CB521CC37F28D395645277441045D3126AD3CDBF033F3B0D3FBC4",
    HOK_ROOT / "common/difficulty_settings/00_difficulty.txt":
        "E5701B6EC59A5C4781BD596291C301A185088AC5F796DD99E840B7D2E972C401",
    HOK_ROOT / "common/military_industrial_organization/organizations/00_generic_organization.txt":
        "830D892C148A8DEDB894E37C72BF9A9ABFEBD1B41EDB504C74CF238E1B00A5E8",
    HOK_ROOT / "common/scripted_triggers/unit_medals_scripted_triggers.txt":
        "D2E0AED9A58F39B7883866B100C18975643DCB7283F0FDF122A1286D05BDEAD2",
    HOK_ROOT / "common/bookmarks/the_gathering_storm.txt":
        "A834B48B0791C82B4DE719639D6951D64EA45176478B76115AA4D7211ADF6DDE",
    HOK_ROOT / "common/scripted_effects/SP_scripted_effects.txt":
        "6F70BC269BB7F30166E51B337FCF675FC3523C004A91161E8AE7CB8EFFEBAD0B",
    HOK_ROOT / "history/general/generic_advisors.txt":
        "B20723056B2A3DD2D258ACC04D05E63B5A345F6562F2E9843C51ADDC6591B219",
    RT56_ROOT / "common/difficulty_settings/00_difficulty.txt":
        "3DBB427D97C056A6F78566D57078EF91D96AB2D941D65453EE195856485D34AF",
    # [2026-09-22]_kpopmodder: Rebase reviewed shared host updates while preserving existing KOR hooks.
    RT56_ROOT / "common/military_industrial_organization/organizations/00_generic_organization.txt":
        "C701A3CFF92AF46925932241E156B9B5F340FAEDCF228BB103F74B985F6F5D35",
    RT56_ROOT / "common/scripted_triggers/unit_medals_scripted_triggers.txt":
        "A103BF15A3BA3F4A0788A7C14F97A575307C28DFFCEFBC2EAEE1718070E503BB",
    RT56_ROOT / "common/bookmarks/the_gathering_storm.txt":
        "064C1ABB1475B8EBFD4E53CAB3D4DCE77CE37B4BE0A0A9EE6EA53988FB36F3B9",
    RT56_ROOT / "history/general/generic_advisors.txt":
        "4EA203FEF355255ABB28A7E59DCEDD3926C764D5CC4844C2B3D9B2269A65923C",
    # [2026-09-22]_kpopmodder: Pin the host character defining MAN's cross-country idea token.
    RT56_ROOT / "common/characters/KOR.txt":
        "979185140DA5A9CA57AC8399A47DA5EBFA9157C9FD2F2AACBD51E7E4E8C078CA",
    # [2026-09-22]_kpopmodder: Preserve all MAN content except the two unrecruited-KOR advisor checks.
    RT56_ROOT / "common/characters/MAN.txt":
        "CFE4943CF980417F047F90E920B1171E1ABBBF1647AEF1E7DC58AE37B7F53BF0",
    VANILLA_ROOT / "common/scripted_effects/SP_scripted_effects.txt":
        "4BC05E35FF893F6D5E2A54321A546416D8BA45777B7404A59A9C40B9083A510E",
    VANILLA_ROOT / "common/decisions/KOR.txt":
        "2B30A4D2B68D254D1123CFD40A0DA0BEC3219B026659621AD272F76006F050D0",
}

STALE_WHOLE_FILES = (
    Path("common/countries/colors.txt"),
    Path("common/countries/cosmetic.txt"),
    Path("common/names/00_names.txt"),
    Path("common/intelligence_agencies/00_intelligence_agencies.txt"),
    Path("common/difficulty_settings/00_difficulty.txt"),
)

KOR_SP_EFFECTS = (
    "SP_create_variant_based_on_country_assault_engineer",
    "SP_create_variant_based_on_country_armored_engineer",
    "SP_create_variant_based_on_country_armored_maintenance",
    "SP_create_variant_based_on_country_armored_signal",
)


