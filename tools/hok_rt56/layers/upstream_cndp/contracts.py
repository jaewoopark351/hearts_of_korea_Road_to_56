#20261203_kpopmodder: Preserve upstream_cndp contracts in the legacy public namespace.
"""Build the selected CNDP update over already integrated RT56 port bytes.

The caller supplies a frozen donor runtime root and owns all writing, source
locks and host collision checks.  These functions never read the live donor or
write files.  Existing regional contracts retain their post-split port bytes.
"""

from __future__ import annotations

import re
import struct
from pathlib import Path
from typing import NamedTuple


#20261108_kpopmodder: Port independent CNDP projects without changing legacy contracts or RT56 world data.
COUNTRY_FLAG = "HOK_KOR_cndp_state_projects_v1"
SUCCESS_FLAG = "HOK_KOR_cndp_developed_v1"
FOCUS_ID = "KOR_comprehensive_national_development_plan"
DECISIONS = "common/decisions/KOR_decision.txt"
FOCUSES = "common/national_focus/korea.txt"
HISTORY = "history/countries/KOR - Korea.txt"
TRIGGERS = "common/scripted_triggers/HOK_KOR_cndp_triggers.txt"
GFX = "interface/HOK_KOR_cndp_icons.gfx"
REGIONS = (
    "jeollabuk", "jeollanam", "gyeongsangbuk", "gyeongsangnam",
    "chungcheongnam", "chungcheongbuk", "hwanghaenam", "hwanghaebuk",
    "pyeongannam", "pyeonganbuk", "hamgyeongnam", "hamgyeongbuk", "gangwon",
)
LEGACY_IDS = tuple("KOR_develop_" + region for region in (
    "jeolla", "gyeongsang", "chungcheong", "hwanghae", "pyeongan", "gangwon", "hamgyeong",
))
NEW_IDS = tuple("HOK_KOR_cndp_develop_" + region for region in REGIONS)
STATE_MAP = {
    527: 527, 1028: 918, 1029: 1144, 1030: 920, 1031: 1145,
    1082: 919, 1083: 917, 1086: 1148, 1087: 1149, 1088: 1150,
    1089: 1151, 1090: 1152, 1091: 1153,
}
PROVINCE_MAP = {source: source + 121 for source in range(13414, 13448)}
_STATES = (1082, 1088, 1030, 1086, 1031, 1087, 1083, 1091, 527, 1089, 1028, 1090, 1029)
_PROVINCES = ((13429,), (10110,), (7121,), (12060, 13435), (7204,),
              (13446,), (), (11915,), (9790,), (), (), (6944,), (1148,))
_TOKEN = re.compile(r'#[^\r\n]*|"(?:\\.|[^"\\])*"|[{}=<>]|[^\s{}=<>#"\ufeff]+')
_ROW = re.compile(r'(?m)^(?P<prefix>[ \t]*(?P<key>[A-Za-z0-9_]+):0 )"(?P<value>(?:\\.|[^"\\\r\n])*)"(?P<suffix>[ \t]*\r?)$')
_NOTE = "#20261108_kpopmodder: Integrate the independent CNDP projects with RT56 geography and English localisation."
_LEGACY_NOTE = "#20261108_kpopmodder: Keep original regional contracts exclusively for unversioned saves."
_HISTORY_NOTE = "#20261108_kpopmodder: Use independent CNDP projects in new games without migrating existing regional contracts."


