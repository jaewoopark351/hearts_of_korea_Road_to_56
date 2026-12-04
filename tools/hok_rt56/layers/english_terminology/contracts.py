#20261203_kpopmodder: Preserve english_terminology contracts in the legacy public namespace.
#!/usr/bin/env python3
"""Reproduce the scoped English wording revision above immutable source layers."""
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
import sys

#20261109_kpopmodder: Translate corporate power semantically without renaming saved IDs or changing historical inputs.
ROOT = Path(__file__).resolve().parents[1]
LOCK_PATH = ROOT / 'tools/hok_english_terminology_lock.json'
SNAPSHOT = ROOT / 'docs/upstream/hok-english-terminology-20261109'
PATHS = frozenset((
    'localisation/english/HOK_KOR_civic_focus_l_english.yml',
    'localisation/english/HOK_KOR_civic_state_l_english.yml',
    'localisation/english/HOK_KOR_civic_ui_l_english.yml',
    'localisation/english/HOK_KOR_fascist_procurement_l_english.yml',
    'localisation/english/korea_event_l_english.yml',
    'localisation/english/korea_focus_l_english.yml',
    'localisation/english/korea_ideas_l_english.yml',
    'localisation/english/replace/korea_decisions_l_english.yml',
))
ROW = re.compile(r'(?m)^([ \t]*([A-Za-z0-9_.-]+):(\d*)[ \t]+")((?:[^"\\\r\n]|\\[^\r\n])*)("[ \t]*(?:#[^\r\n]*)?\r?$)')
TOKENS = re.compile(r'\$[^$\r\n]+\$|\[[^\]\r\n]+\]|§.|£[A-Za-z0-9_]+|@[A-Z][A-Z0-9]{2}|\\[nrt"\\]')


