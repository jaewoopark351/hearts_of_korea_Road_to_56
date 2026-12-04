#20261203_kpopmodder: Preserve upstream_commanders contracts in the legacy public namespace.
#!/usr/bin/env python3
"""Reproduce the selected Korean commander unlock and legacy-save guard."""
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

#20261114_kpopmodder: Keep the five-file commander delta terminal and reversible above unchanged source pins.
ROOT = Path(__file__).resolve().parents[1]
SNAPSHOT = ROOT / 'docs/upstream/hok-commander-unlock-20261114'
LOCK_PATH = ROOT / 'tools/hok_commander_unlock_lock.json'
CHARACTERS = 'common/characters/KOR.txt'
FOCUS = 'common/national_focus/korea.txt'
HISTORY = 'history/countries/KOR - Korea.txt'
ENGLISH = 'localisation/english/HoK_start_game_setup_l_english.yml'
KOREAN = 'localisation/korean/HoK_start_game_setup_l_korean.yml'
PATHS = frozenset((CHARACTERS, FOCUS, HISTORY, ENGLISH, KOREAN))
IDS = ('KOR_Beomdo_Hong', 'KOR_Jwajin_Kim', 'KOR_Junggeun_Ahn')
TARGET = 'KOR_prepare_for_the_next_war'
MARKER = 'HOK_KOR_commander_focus_unlock_v1'
NOTE = b'#20261114_kpopmodder: Move the three commanders\' unlock notice to the next-war focus.'


