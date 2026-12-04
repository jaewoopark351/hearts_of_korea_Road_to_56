#20261203_kpopmodder: Preserve korean_equipment_localisation contracts in the legacy public namespace.
#!/usr/bin/env python3
"""Reproduce the exact Korean host merge, English names, and reviewed dependency edge."""
from __future__ import annotations

import argparse
from collections import Counter
import csv
from functools import lru_cache
import hashlib
import io
import json
from pathlib import Path
import re
import subprocess
import sys

#20261110_kpopmodder: Preserve HOK equipment names and explicitly name the RT56 successors without changing equipment or research.
ROOT = Path(__file__).resolve().parents[1]
LOCK_PATH = ROOT / 'tools/hok_equipment_localisation_lock.json'
SNAPSHOT = ROOT / 'docs/upstream/hok-equipment-localisation-20261110'
LOCALES = ('english', 'korean')
CONFLICT_KEYS = (
    'KOR_motorized_equipment_1',
    'KOR_mechanized_equipment_1', 'KOR_mechanized_equipment_1_short',
    'KOR_mechanized_equipment_2', 'KOR_mechanized_equipment_2_short',
    'KOR_mechanized_equipment_3', 'KOR_mechanized_equipment_3_short',
    'KOR_amphibious_mechanized_equipment_1', 'KOR_amphibious_mechanized_equipment_1_short',
    'KOR_amphibious_mechanized_equipment_2', 'KOR_amphibious_mechanized_equipment_2_short',
    'KOR_motorized_rocket_equipment_1', 'KOR_motorized_rocket_equipment_1_short',
)
ADDITIONAL_KEYS = ('KOR_mechanized_equipment_x', 'KOR_mechanized_equipment_x_short',
                   'KOR_mechanized_equipment_x_2', 'KOR_mechanized_equipment_x_2_short')
GUARD_KEYS = ('KOR_motorized_equipment_0', 'KOR_motorized_equipment_0_short',
              'KOR_motorized_equipment_1_short')
ROW = re.compile(r'^\s*([^#\s][^:]*):([0-9]*)\s+"((?:[^"\\]|\\.)*)"\s*(?:#.*)?$')
TOKENS = re.compile(r'\$[^$\r\n]+\$|\[[^\]\r\n]+\]|§.|£[A-Za-z0-9_]+|\\[nrt"\\]')
NOTE = '#20261110_kpopmodder: Preserve HOK equipment names and name the RT56 successors in both languages.'
DESCRIPTOR = 'descriptor.mod'
DESCRIPTOR_NOTE = '#20261110_kpopmodder: Keep compatibility localisation after the active RT56 Korean translation.'
RTK_DEPENDENCY = 'The Road to 56 Korean Translation'
PREVIOUS_LEDGER_HASHES = (
    '45C2532953970A0EA5F6245349ABE6CECDECB4A9EBA3D4677761980B5B88DAE1',
    '7C507D6BF4E4FD0304061F6711A23485895BCE042B1655D1189C3060D774EC77',
    '58AC0D552EF271E4C16F815AE31529EF9588ED5B95B9BFBE1615E6ED5BE85811',
    '20C81600A57CD58A6B4181786E3B90FEA54EB4BEC707E32BC52DB683886FCD2E',
    '8B5C7E14A5180610D0042CD16B5FE00068D438B5A4A37FFCD5063D78A4F4D3F2',
)


