#20261203_kpopmodder: Preserve migrate_hok_ids contracts in the legacy public namespace.
#!/usr/bin/env python3
"""Rewrite HOK-owned script/localisation references to the RT56 map IDs.

This is deliberately separate from shared-file rebasing.  Files owned by RT56
or vanilla are excluded here and must be rebuilt from their current host copy,
with only the reviewed HOK delta applied.
"""

from __future__ import annotations

import argparse
import hashlib
import re
import sys
from pathlib import Path
from source_snapshot import FOCUS_UPDATE_PATHS, apply_english_translation, remove_shipbuilding_update, remove_feature_update

from build_rt56_map import (
    HOK_ROOT,
    PROVINCE_ID_MAP,
    REPO_ROOT,
    STATE_ID_MAP,
)


TEXT_ROOTS = ("common", "events", "history", "localisation")
TEXT_SUFFIXES = {".txt", ".yml", ".gui", ".gfx", ".asset", ".csv"}

HOK_MANCHURIA_STATE_IDS = (716, 745, 328, 717, 714, 761, 715, 610)
RT56_MANCHURIA_SPLIT_STATE_IDS = tuple(range(941, 948))
MANCHURIA_STATE_IDS = (
    *HOK_MANCHURIA_STATE_IDS,
    *RT56_MANCHURIA_SPLIT_STATE_IDS,
)

# These are rebased from RT56 in a separate integration step.  Migrating the
# donor whole-file copy would reintroduce the exact stale overrides this port
# is designed to remove.
SHARED_MERGE_PATHS = {
    "common/decisions/KOR.txt",
    "common/decisions/JAP.txt",
    "common/national_focus/china_shared_TSR.txt",
    "common/on_actions/14_sea_on_actions.txt",
    "common/peace_conference/ai_peace/SOV.txt",
    "common/peace_conference/ai_peace/USA.txt",
    "common/scripted_triggers/JAP_scripted_triggers.txt",
    "events/SEA_Japan.txt",
    "events/WTT_Japan.txt",
    "history/countries/JAP - Japan.txt",
}

