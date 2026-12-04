#20261203_kpopmodder: Preserve check_upstream_content contracts in the legacy public namespace.
#!/usr/bin/env python3
"""Independently inspect the selected 2026-11-08 port's physical source bytes.

This is an ordered Clausewitz AST/source check. It does not run the game or
prove UI rendering, executed rewards, elapsed timers or save compatibility.
The generator and its transformation modules are deliberately not imported.
"""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
import hashlib
import json
from pathlib import Path
import re
import struct
from typing import Callable, Iterator


#20261108_kpopmodder: Derive independent source expectations from the frozen allocation, prior port and host snapshots.
ROOT = Path(__file__).resolve().parent.parent
VANILLA_ROOT = Path(r"C:\Program Files (x86)\Steam\steamapps\common\Hearts of Iron IV")
RT56_ROOT = Path(r"C:\Program Files (x86)\Steam\steamapps\workshop\content\394360\820260968")
SNAPSHOT = "docs/upstream/hok-content-update-20261108"
DECISIONS = "common/decisions/KOR_decision.txt"
FOCUSES = "common/national_focus/korea.txt"
TRIGGERS = "common/scripted_triggers/HOK_KOR_cndp_triggers.txt"
COUNTRY = "HOK_KOR_cndp_state_projects_v1"
SUCCESS = "HOK_KOR_cndp_developed_v1"
FOCUS = "KOR_comprehensive_national_development_plan"
LEGACY = tuple("KOR_develop_" + r for r in (
    "jeolla", "gyeongsang", "chungcheong", "hwanghae", "pyeongan", "gangwon", "hamgyeong"))
STATE_MAP = {527: 527, 1028: 918, 1029: 1144, 1030: 920, 1031: 1145,
             1082: 919, 1083: 917, 1086: 1148, 1087: 1149, 1088: 1150,
             1089: 1151, 1090: 1152, 1091: 1153}
PROVINCE_MAP = dict(zip(range(13414, 13448), range(13535, 13569)))
_LEX = re.compile(r'#[^\r\n]*|"(?:\\.|[^"\\])*"|[{}]|[=!<>?]+|[^\s{}=!<>?#"\ufeff]+')
_ROWS = re.compile(r'^ ([A-Za-z0-9_.]+):0 "((?:\\.|[^"\\\r\n])*)"[ \t]*\r?$', re.M)


