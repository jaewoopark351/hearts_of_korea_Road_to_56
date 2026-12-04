#20261203_kpopmodder: Preserve review_followup contracts in the legacy public namespace.
#!/usr/bin/env python3
"""Reproduce the exact civic-display and inland-marker follow-up revision."""
from __future__ import annotations

import argparse
import csv
from functools import lru_cache
import hashlib
import io
import json
from pathlib import Path
import re
import sys

#20261109_kpopmodder: Keep the four reviewed repairs reversible above unchanged content, split and host contracts.
ROOT = Path(__file__).resolve().parents[1]
LOCK_PATH = ROOT / 'tools/hok_review_followup_lock.json'
SNAPSHOT = ROOT / 'docs/upstream/hok-review-followup-20261109'
PATHS = frozenset((
    'common/scripted_effects/HOK_KOR_civic_effects.txt',
    'localisation/english/HOK_KOR_civic_state_l_english.yml',
    'localisation/korean/HOK_KOR_civic_state_l_korean.yml',
    'map/buildings.txt',
))


