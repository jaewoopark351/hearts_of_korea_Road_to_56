#20261203_kpopmodder: Preserve check_korean_second_wave contracts in the legacy public namespace.
#!/usr/bin/env python3
"""Read-only contracts for the pinned 134-focus second wave; no engine proof."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import struct
import subprocess
from pathlib import Path

from check_korean_focus_update import (
    Block, Entry, FOCUS_PATH, PREFIX, SHINE_EFFECT, SHINE_OVERLAY,
    ROOT, RT56_ROOT, VANILLA_ROOT, children, effective_files, focus_blocks,
    check_new_id_collisions, check_pp_only_project, named, one, parse, read, read_check_payload, replace_entry,
    require, scalar, walk,
)
from validate_port import localisation_keys, mask_comments, top_level_block_keys
from build_rt56_map import PROVINCE_ID_MAP, STATE_ID_MAP
from migrate_hok_ids import apply_post_migration_fixes, replace_tokens
from source_snapshot import (
    SECOND_WAVE_ASSET_PATHS, SECOND_WAVE_RUNTIME_PATHS,
    SECOND_WAVE_SPRITE_PATHS, read_second_wave_source, read_source_file,
    policy_update_lock, read_policy_source, second_wave_lock,
    localisation_update_lock, read_localisation_source,
    material_cycle_lock, read_material_cycle_source,
    git_command, prose_update_lock, read_prose_source,
    focus_tooltip_update_lock, remove_focus_tooltip_update,
    prerequisite_update_lock, remove_focus_prerequisite_update,
    royal_update_lock, remove_royal_update,
    CIVIC_UPDATE_RUNTIME_PATHS, civic_update_lock, read_civic_source, remove_civic_update,
    remove_english_translation,
    shipbuilding_update_lock, read_shipbuilding_source, remove_shipbuilding_update as _remove_shipbuilding_update,
    feature_update_lock, remove_feature_update, verify_feature_snapshot,
    democratic_layout_lock, remove_democratic_layout_update, verify_democratic_layout_snapshot,
    remove_prospecting_focus,
)


#20261031_kpopmodder: Audit earlier layers only after verifying and reversing the exact approved feature output.
