#20261203_kpopmodder: Preserve source_snapshot contracts in the legacy public namespace.
#!/usr/bin/env python3
"""Materialize the reviewed HOK base plus the selected Korean update.

Gameplay inputs use immutable Git objects. The separately reviewed artwork
uses an explicit hash-pinned working-tree snapshot; neither source is modified.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
from functools import lru_cache
from pathlib import Path

# [2026-09-22]_kpopmodder: Pin the old donor and selected Korean commits separately.
REPO_ROOT = Path(__file__).resolve().parents[1]
DONOR_ROOT = Path(r"C:\hoi\hearts_of_korea")
LOCK_PATH = Path(__file__).with_name("hok_source_lock.json")
#20261105_kpopmodder: Keep all audited generator inputs outside the mod tree after artifact relocation.
SOURCE_CACHE_ROOT = Path(r"C:\hoi\test\hok-rt56-source-cache\sources")
HOK_ROOT = SOURCE_CACHE_ROOT / "hok-887930f-korea-118d7b5"
BASE_COMMIT = "887930f6e88c80568d62dab9cfbe1ba8a498a252"
CONTENT_COMMIT = "da815305e3ce00186a487b3a378bf8536ff59146"
UPDATE_COMMIT = "118d7b53dfdbc120fcfe4b9d6792e66b2b519be7"
AI_PATH = "common/ai_strategy_plans/KOR_historical_strategy_plan.txt"


#20261107_kpopmodder: Project only a verified final split output before enforcing unchanged historical layer locks.
