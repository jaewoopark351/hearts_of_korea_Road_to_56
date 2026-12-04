#20261203_kpopmodder: Preserve check_review_followup contracts in the legacy public namespace.
"""Independently check the bounded 2026-11-09 review follow-up.

The review delta uses only standard-library code and does not import its own
generator or transformation modules. A later English terminology revision is
projected only after its exact-byte proof, before this independent repair check.
"""

from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import sys


#20261109_kpopmodder: Check the narrow display and placement delta independently of its generators.
ROOT = Path(__file__).resolve().parents[1]
LOCK_RELATIVE = "tools/hok_review_followup_lock.json"
SNAPSHOT_RELATIVE = "docs/upstream/hok-review-followup-20261109"
EFFECTS = "common/scripted_effects/HOK_KOR_civic_effects.txt"
ENGLISH = "localisation/english/HOK_KOR_civic_state_l_english.yml"
KOREAN = "localisation/korean/HOK_KOR_civic_state_l_korean.yml"
BUILDINGS = "map/buildings.txt"
PATHS = frozenset((EFFECTS, ENGLISH, KOREAN, BUILDINGS))
BASE_COMMIT = "f8fdd821cf80dd291b02a59b55e8d85fe558a9b3"
REVISION = "2026-11-09-review-followup-v1"
MANIFEST = "1963361040482473746"
CHANGE_KEY = "HOK_KOR_chaebol_influence_change_tt"
CHANGE_VALUE = "$HOK_KOR_chaebol_influence$: $RIGHT|=0$"
EFFECT_NOTE = (
    "#20261109_kpopmodder: Display guarded legacy civic changes without changing "
    "values, order or once-only registration."
)
LOCALE_NOTE = (
    "#20261109_kpopmodder: Name the signed chaebol influence change without "
    "assigning a positive or negative policy judgement."
)
MAP_ROW = b"1153;floating_harbor;4725.00;9.50;1289.00;-4.47;10065\r\n"
_CHANGES = {
    "HOK_KOR_legacy_cooperation_adjustment": (
        ("HOK_KOR_chaebol_influence", "10", CHANGE_KEY),
        ("HOK_KOR_procurement_corruption", "5", "HOK_KOR_procurement_corruption_change_tt"),
        ("HOK_KOR_institutional_capture", "5", "HOK_KOR_institutional_capture_change_tt"),
    ),
    "HOK_KOR_legacy_taming_adjustment": (
        ("HOK_KOR_chaebol_influence", "-10", CHANGE_KEY),
        ("HOK_KOR_civic_influence", "5", "HOK_KOR_civic_influence_change_tt"),
        ("HOK_KOR_procurement_corruption", "-5", "HOK_KOR_procurement_corruption_change_tt"),
    ),
}
_LEXER = re.compile(
    rb'(?P<space>\s+)|(?P<comment>#[^\r\n]*)|'
    rb'(?P<string>"(?:\\.|[^"\\])*")|(?P<operator>[{}=<>!])|'
    rb'(?P<atom>[^\s{}=<>!"#]+)'
)


