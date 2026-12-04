#20261203_kpopmodder: Preserve upstream_scientists contracts in the legacy public namespace.
#!/usr/bin/env python3
"""Reproduce the selected Korean recruitment portraits and name-pool exclusions."""
from __future__ import annotations

import argparse
import csv
from functools import lru_cache
import hashlib
import io
import json
from pathlib import Path
import re
import struct
import sys


#20261112_kpopmodder: Preserve the audited donor artwork and bounded KOR delta above unchanged historical inputs.
ROOT = Path(__file__).resolve().parents[1]
SNAPSHOT = ROOT / "docs/upstream/hok-scientist-update-20261112"
NAME_SNAPSHOT = ROOT / "docs/upstream/hok-scientist-name-exclusions-20261112"
OPERATIVE_SNAPSHOT = ROOT / "docs/upstream/hok-operative-portraits-20261112"
LOCK_PATH = ROOT / "tools/hok_scientist_update_lock.json"
NAMES_SOURCE = "common/names/00_names.txt"
NAMES = "common/names/zz_hok_rt56_names.txt"
PORTRAITS = "portraits/00_portraits_KOR.txt"
GFX = "interface/HOK_KOR_scientist_portraits.gfx"
OPERATIVE_GFX = "interface/HOK_KOR_operative_portraits.gfx"
SPRITES = {
    f"GFX_HOK_KOR_scientist_{gender}_{number:02}":
        f"gfx/leaders/scientists/HOK_KOR/portrait_HOK_KOR_scientist_{gender}_{number:02}.dds"
    for gender in ("female", "male") for number in range(1, 5)
}
OPERATIVE_SPRITES = {
    f"GFX_HOK_KOR_operative_{gender}_{number:02}":
        f"gfx/leaders/operatives/HOK_KOR/portrait_HOK_KOR_operative_{gender}_{number:02}.dds"
    for gender in ("female", "male") for number in range(1, 5)
}
OLD = frozenset((NAMES, PORTRAITS))
SCIENTIST_PATHS = frozenset((NAMES, PORTRAITS, GFX, *SPRITES.values()))
OPERATIVE_ADDITIONS = frozenset((OPERATIVE_GFX, *OPERATIVE_SPRITES.values()))
PATHS = SCIENTIST_PATHS | OPERATIVE_ADDITIONS
SOURCE_PATHS = (SCIENTIST_PATHS - {NAMES}) | {NAMES_SOURCE}
DOCUMENTS = frozenset((
    "AGENTS.md", "docs/HOK_KOREAN_SCIENTIST_PORTRAIT_PLAN.md",
    "docs/data/HOK_KOREAN_RANDOM_NAME_LOCALISATION_MANIFEST.json",
    "docs/data/HOK_KOREAN_SCIENTIST_PORTRAIT_ASSET_MANIFEST.json",
    "docs/incidents/2026-11-12-korean-random-name-localisation.md",
    "docs/incidents/2026-11-12-korean-scientist-portraits.md",
))
REFERENCES = frozenset((
    "RT56/descriptor.mod", "RT56/common/names/00_names.txt",
    "RT56/portraits/00_portraits.txt", "RT56/portraits/r56_portraits.txt",
    "RT56/portraits/02_tiger_portraits.txt", "RT56/portraits/00_portraits_operatives.txt",
    "VANILLA/launcher-settings.json", "VANILLA/common/names/00_names.txt",
    "VANILLA/portraits/998_scientist_portraits.txt", "VANILLA/interface/_scientists_portraits.gfx",
))
EXCLUSION_NOTE = "#20261112_kpopmodder: Remove Geunhye from the shared KOR female-name pool at user request."
FOLLOWUP_NOTE = "#20261112_kpopmodder: Exclude verified modern-politician name combinations from the shared KOR name pool."
EXCLUDED_NAMES = {
    "male": ("Gun", "Woong", "Yoon-Gi", "Yoongi", "Jaeyoung", "Jinho", "Jiwon", "Jungho", "Junghoon",
             "Minseok", "Minsoo", "Sanghoon", "Sungho", "Sunghoon", "Sungmin"),
    "female": ("Bora", "Ji-young", "Kyung-hee", "Jiyoung", "Kyunghee"),
}


