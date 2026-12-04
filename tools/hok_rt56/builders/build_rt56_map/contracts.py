#20261203_kpopmodder: Preserve build_rt56_map contracts in the legacy public namespace.
#!/usr/bin/env python3
"""Build the Hearts of Korea map delta on top of the pinned RT56 map.

The donor and Workshop trees are immutable inputs.  Every output is written
under this repository.  The script refuses to run when a pinned input hash no
longer matches, because silently rebuilding against a newer Workshop snapshot
would make the resulting port impossible to audit.
"""

from __future__ import annotations

import argparse
import hashlib
import re
import struct
import sys
from collections import Counter, defaultdict
from decimal import Decimal, ROUND_FLOOR
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
# [2026-09-22]_kpopmodder: Use the reviewed donor snapshot, excluding unrelated updates.
from source_snapshot import HOK_ROOT
RT56_ROOT = Path(
    r"C:\Program Files (x86)\Steam\steamapps\workshop\content\394360\820260968"
)
VANILLA_ROOT = Path(r"C:\Program Files (x86)\Steam\steamapps\common\Hearts of Iron IV")

EXPECTED_SHA256 = {
    HOK_ROOT / "map/definition.csv": "0DD53CE40928593FA59C4661863EA4257BDC1E3EC8FDA6D3F790C319A2F8F228",
    HOK_ROOT / "map/provinces.bmp": "A00EC0E8C18E9F405FC7E7EA59A77848870F03C79E9E5F78CF6E12272D867600",
    HOK_ROOT / "map/buildings.txt": "DA7A22BC7F3996FC89496BEE248B530FA7039917564AD50B09F6B05A7F574A53",
    HOK_ROOT / "map/railways.txt": "BF651E0ED911AE67BE40592115E3BACD96E30950E8D64302E19EA2FAF853FD0C",
    HOK_ROOT / "map/supply_nodes.txt": "E34602B74E50A9A77CA5995EB621111F81B70D8D3DA84FD6B175FA2BB0E7E396",
    HOK_ROOT / "map/unitstacks.txt": "2A794AAC4EFD8752E70FF1E72235A16904A2860B6C41D801EED8DF39AF2413D9",
    HOK_ROOT / "map/strategicregions/186-Korea.txt": "A52B44F8D1FF6CA2638666014E3C82EDAA19186BC047C131F27EFE3EAE97E80E",
    HOK_ROOT / "history/states/525-South Korea.txt": "D9AC2E47161042DDBB2C508C4B07C4C46B7A55F7C1B17B3F550394D59D2AF035",
    HOK_ROOT / "history/states/527-North Korea.txt": "10910C113D3411E38105BAD3A23E242E5BEFDC34BB86C2B36A2237A3A742A636",
    HOK_ROOT / "history/states/528-Nagasaki.txt": "7ED9DFE5BE88BC05B61B02186654AB9D422A76B72E8CB4391D1BFA2142FC8049",
    HOK_ROOT / "history/states/1028 - Hamgyong.txt": "AA78EBB97BE029CA741CD41AC60F7B47974EC05B7DE702CE199404EF453CF759",
    HOK_ROOT / "history/states/1029 - Gangwon.txt": "722BF8DF0B7D9AB8311B9AFFD6B96394F3BF55066312847B168459A0B4710854",
    HOK_ROOT / "history/states/1030 - Gyeongsang.txt": "4EE5219EA4927EE05D2D7BA0153EC86693A273F7D62C29CE6112FD2F8CC18C30",
    HOK_ROOT / "history/states/1031 - Chungcheong Jeolla.txt": "519A076648462C8D7A202CEE77879E2FCB31BC322A35F788F53702BCA12EBA67",
    HOK_ROOT / "history/states/1082 - Jeolla.txt": "42BED2B37CCE3109A5E71F03BDDFE1B3A3C08F5A79CA103F4A2CBA61C643AE7D",
    HOK_ROOT / "history/states/1083 - Hwanghae.txt": "3830F398FE1D316A70B719FCCA445EC9F94658F1230BCBFB059BA753C85E04FB",
    HOK_ROOT / "history/states/1084 - Jeju.txt": "4EB50FA4D264E6C619552E90F38E455671C22FFAB508AE8C9D4D004FCF220714",
    HOK_ROOT / "history/states/1085 - Tsushima.txt": "CE45376BB74D5AE944BCEBD7F964DE87AF9D025618FD863D385B2ED73836752F",
    RT56_ROOT / "map/definition.csv": "005BB6052AEDBAA85FFE4607B21398A33055624A78C2F822F116AE895B58393E",
    RT56_ROOT / "map/provinces.bmp": "B41B67B844407C70EB393E6979DCB8EE718BA76596ECEB2A9CCD38171156580F",
    # [2026-09-22]_kpopmodder: Pin audited host placements and networks; Korean delta remains unchanged.
    RT56_ROOT / "map/buildings.txt": "807C419FEB4CB107BFE73EBFE82FEA01B895977751F01D604A3C8ACE1FB3B42E",
    RT56_ROOT / "map/railways.txt": "0CFEF6244DF5A04A8EBE0C1027C27287C375F31CBDA94F265FC549DF6CC61547",
    RT56_ROOT / "map/supply_nodes.txt": "3C5D4998860ECFEBE8EF234D7756E450B0051D3D6C031C308855A84D3A41B1AD",
    RT56_ROOT / "map/unitstacks.txt": "CF3B8BB6736F61F216D5BB789024795135A62E49BD669BD94721091CE177018C",
    RT56_ROOT / "map/strategicregions/186-Korea.txt": "7DE709723F219D435693D3C37641D724F1CBB1FB67C4CC99A4940F10533D2DCC",
    RT56_ROOT / "history/states/525-South Korea.txt": "2973C57539CF1FA9A8E09430C02AE76D0E27EB3F189E169C68A8F95B035B8772",
    RT56_ROOT / "history/states/527-North Korea.txt": "93B7536CDADDC263EF73E7A93DBD7E4233CF7E69FA46DAF9685A251A1B9E2E77",
    RT56_ROOT / "history/states/528-Nagasaki.txt": "85D237EF932FC45F0CF152F107A7BDEB9BAB362C32F842010D5BDB53E649458A",
    RT56_ROOT / "history/states/917-Hwanghae.txt": "D11EDC8E0CDCA2A604CFA0CC535E9033E696E23C911DA1CDAD09F171C8B23D82",
    RT56_ROOT / "history/states/918-Hamgyong.txt": "B057B15D33E068D27C32C176BF79A717154E8323205AD6E512308A24872B527B",
    RT56_ROOT / "history/states/919-Jeolla.txt": "F6E8DCC3ECB96A9E6C25E535816F5FC967E05CB5A743F4695169A126555CB064",
    RT56_ROOT / "history/states/920-Gyeongsang.txt": "DED093FD53A6D61672582D27945FD0F9F17BFC707C76768C9E433A380B14C4BB",
    VANILLA_ROOT / "map/provinces.bmp": "E131D30E5DCB13D9C2A8598F820A2DE0AE9828F3A24F2BDDC1BCFFF40F71660A",
    VANILLA_ROOT / "map/buildings.txt": "4A336B6245026FCC693ED2BE7AE316A164135585AEC945EA190E32B8E65F4094",
    VANILLA_ROOT / "map/railways.txt": "86CC3FBA40F39442BB4BF883A51740951C09073C5234E6B7B744D966FA2EE455",
}

# RT56 currently ends at province 13534.  HOK RGB values are globally unique
# in that snapshot, so only the numeric IDs have to move.
PROVINCE_ID_MAP = {old: 13535 + (old - 13414) for old in range(13414, 13448)}

# RT56 already owns the semantically equivalent Hwanghae, Hamgyong, Jeolla,
# and Gyeongsang states.  Reuse those stable IDs and allocate only states that
# RT56 does not have.
STATE_ID_MAP = {
    1028: 918,   # Hamgyong
    1029: 1144,  # Gangwon (new)
    1030: 920,   # Gyeongsang
    1031: 1145,  # Chungcheong (new)
    1082: 919,   # Jeolla
    1083: 917,   # Hwanghae
    1084: 1146,  # Jeju (new)
    1085: 1147,  # Tsushima (new)
}

HOK_STATE_SOURCES = {
    525: "525-South Korea.txt",
    527: "527-North Korea.txt",
    528: "528-Nagasaki.txt",
    1028: "1028 - Hamgyong.txt",
    1029: "1029 - Gangwon.txt",
    1030: "1030 - Gyeongsang.txt",
    1031: "1031 - Chungcheong Jeolla.txt",
    1082: "1082 - Jeolla.txt",
    1083: "1083 - Hwanghae.txt",
    1084: "1084 - Jeju.txt",
    1085: "1085 - Tsushima.txt",
}

STATE_OUTPUT_NAMES = {
    525: "525-South Korea.txt",
    527: "527-North Korea.txt",
    528: "528-Nagasaki.txt",
    917: "917-Hwanghae.txt",
    918: "918-Hamgyong.txt",
    919: "919-Jeolla.txt",
    920: "920-Gyeongsang.txt",
    1144: "1144-Gangwon.txt",
    1145: "1145-Chungcheong.txt",
    1146: "1146-Jeju.txt",
    1147: "1147-Tsushima.txt",
}

KOREA_STATE_IDS = set(STATE_OUTPUT_NAMES)
BUILDING_TARGET_STATES = KOREA_STATE_IDS - {528}
#20261011_kpopmodder: Limit rocket-site uniqueness to the eight mainland states.
KOREAN_MAINLAND_STATES = BUILDING_TARGET_STATES - {1146, 1147}
EXPECTED_OVERLAY_PIXELS = 1889
COASTAL_FALSE_PROVINCES = {4126, 7125, 7175, 7204, 10065}

# These seven donor rows are byte-for-byte vanilla placements, but the pinned
# RT56 buildings database no longer contains them.  A plain donor-vs-vanilla
# delta therefore drops ports that the restored HOK coastline needs.  Keep the
# allowlist narrow: hundreds of other vanilla-identical donor rows are absent
# from RT56 and must not be restored wholesale.
REQUIRED_KOREAN_COASTAL_SPAWN_ROWS = (
    (b"1030;naval_base_spawn;4825.00;9.78;1251.00;1.57;7932", 7121),
    (b"1030;naval_base_spawn;4826.00;9.70;1245.00;1.57;7932", 13556),
    (b"1030;naval_base_spawn;4816.00;9.50;1233.00;0.79;7932", 12060),
    (b"1030;naval_base_spawn;4804.00;9.50;1226.00;0.32;2708", 1054),
    (b"1031;naval_base_spawn;4778.00;9.50;1263.00;-2.36;2781", 13564),
    (b"1082;naval_base_spawn;4779.00;9.50;1238.00;-2.21;2781", 13546),
    (b"1030;naval_base_spawn;4825.00;9.90;1266.00;-4.51;7932", 11912),
)
EXPECTED_RT56_COASTAL_WITHOUT_SPAWN = {490, 1201, 10715}

# These placements have the same donor/vanilla relationship as the coastal
# rows above: the HOK geometry moved their original vanilla sites, while RT56
# omitted those exact rows.  Without narrowly restoring them, the generated
# Korean states have no valid air/rocket placement site at runtime.
REQUIRED_KOREAN_STATE_SITE_ROWS = (
    (b"1083;air_base;4766.00;9.53;1284.00;6.14;0", 13559),
    (b"1082;air_base;4781.00;9.70;1237.00;4.03;0", 13546),
    (b"1082;rocket_site_spawn;4785.00;9.70;1230.00;1.82;0", 10110),
    #20261011_kpopmodder: Restore the vanilla-identical HOK Hamgyong site omitted by the two-way delta.
    (b"1028;rocket_site_spawn;4816.00;9.70;1333.00;1.13;0", 6922),
)
REQUIRED_STATE_SITE_TYPES = (b"air_base", b"rocket_site_spawn")

#20261001_kpopmodder: Select the HOK airbase site where the RT56 merge retained a second site in the same Korean state.
KOREAN_AIR_BASE_SITE_OVERRIDES = (
    (
        b"527;air_base;4784.00;14.15;1336.00;2.38;0",
        b"527;air_base;4770.21;10.70;1308.47;2.17;0",
        527,
    ),
    (
        b"919;air_base;4787.00;9.62;1254.00;1.47;0",
        b"1031;air_base;4782.00;9.68;1257.00;2.43;0",
        1145,
    ),
)

#20261011_kpopmodder: Select only the two reviewed HOK rocket sites over three exact host placements.
KOREAN_ROCKET_SITE_OVERRIDES = (
    (
        (
            (b"527;rocket_site_spawn;4784.00;12.82;1312.00;5.72;0", 10083),
            (b"918;rocket_site_spawn;4827.00;9.65;1341.00;1.39;0", 959),
        ),
        b"1028;rocket_site_spawn;4816.00;9.70;1333.00;1.13;0",
        918, 6922,
    ),
    (
        ((b"919;rocket_site_spawn;4788.00;9.70;1254.00;2.71;0", 7175),),
        b"1031;rocket_site_spawn;4785.00;9.68;1255.00;3.78;0",
        1145, 13563,
    ),
)
#20261011_kpopmodder: A buildings-only build must preserve the existing audited railway output.
BUILDINGS_ONLY_RAILWAY_SHA256 = "D424E72B580B35C836B0881D6D6C18744B5C747C1652BD25D3E555D65FFED89E"

EXPECTED_STATE_VICTORY_POINTS = {
    525: {7125, 7221, 12040, 13535},
    527: {4052, 11835, 6963, 13536},
    528: {1025, 9950, 10092},
    917: {13559},
    918: {6928, 6822, 848, 6944},
    919: {13551, 13545},
    920: {4056, 13557},
    1144: {13539},
    1145: {11977},
    1146: set(),
    1147: set(),
}


