#20261203_kpopmodder: Preserve check_korean_focus_update contracts in the legacy public namespace.
#!/usr/bin/env python3
"""Read-only semantic checks for the audited Korean focus update.

This checks ordered source blocks and a deliberately limited Boolean model.
It does not execute HOI4 scripts or prove runtime scope, AI scheduling, load
precedence, repeatable-decision lifecycle, or DLC behaviour.
"""

from __future__ import annotations

import argparse
import copy
import hashlib
import json
import re
import struct
from dataclasses import dataclass
from pathlib import Path

from build_rt56_map import PROVINCE_ID_MAP, STATE_ID_MAP
from migrate_hok_ids import apply_post_migration_fixes, replace_tokens
from source_snapshot import FOCUS_UPDATE_PATHS, policy_update_lock, read_policy_source, read_source_file, remove_english_translation, remove_shipbuilding_update, remove_feature_update
from validate_port import ROOT, RT56_ROOT, VANILLA_ROOT, localisation_keys, mask_comments, matching_brace


# [2026-09-22]_kpopmodder: Preserve repeated keys and order; this reader never serializes production scripts.
