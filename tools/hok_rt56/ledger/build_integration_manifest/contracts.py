#20261203_kpopmodder: Preserve build_integration_manifest contracts in the legacy public namespace.
#!/usr/bin/env python3
"""Build the complete donor-to-compat integration classification ledger.

The input tree is read-only.  The generated CSV covers every non-Git,
non-documentation file in the pinned HOK donor snapshot and refuses to rely on
the default ADD/ASSET_COPY rules for any exact-path RT56 collision.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import subprocess
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

from build_rt56_map import HOK_ROOT, REPO_ROOT, RT56_ROOT, VANILLA_ROOT
from source_snapshot import (
    icon_lock, read_icon_source, source_record, SECOND_WAVE_FOCUS_PATH,
    SECOND_WAVE_RUNTIME_PATHS, second_wave_records, read_second_wave_source,
    policy_update_lock, read_policy_source,
    localisation_update_lock, read_localisation_source,
    material_cycle_lock, read_material_cycle_source,
    prose_update_lock, read_prose_source,
    focus_tooltip_update_lock, prerequisite_update_lock, remove_focus_prerequisite_update,
    royal_update_lock, remove_royal_update,
    CIVIC_UPDATE_MODIFIED_PATHS, civic_update_lock, read_civic_source, remove_civic_update,
    english_translation_lock, english_comment_translation_lock, remove_english_translation,
    shipbuilding_update_lock, read_shipbuilding_source, remove_shipbuilding_update,
    feature_update_lock, remove_feature_update, verify_feature_snapshot,
    democratic_layout_lock, remove_democratic_layout_update, verify_democratic_layout_snapshot,
    PROSPECTING_AUDIO, apply_prospecting_focus, remove_prospecting_focus,
    prospecting_additions, prospecting_lock, read_prospecting_audio, verify_prospecting_snapshot,
)


# [2026-09-22]_kpopmodder: Keep the canonical ledger path and identify the historical base plus Korean update per row.
OUTPUT = REPO_ROOT / "docs/audits/2026-09-06-production-file-classification.csv"
EXPECTED_DONOR_FILES = 1031
EXPECTED_RT56_COLLISIONS = 73

BINARY_SUFFIXES = {
    ".anim",
    ".bmp",
    ".dds",
    ".mesh",
    ".ogg",
    ".png",
    ".tga",
    ".wav",
}


