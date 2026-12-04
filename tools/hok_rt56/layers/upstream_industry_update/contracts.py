#20261203_kpopmodder: Preserve upstream_industry_update contracts in the legacy public namespace.
#!/usr/bin/env python3
"""Reproduce the selected November 10 donor industry delta over the RT56 port."""
from __future__ import annotations

import argparse
import csv
from functools import lru_cache
import hashlib
import io
import json
from pathlib import Path
import re
import subprocess
import sys

#20261110_kpopmodder: Keep the author's separate provincial investments and reward update above immutable earlier merges.
ROOT = Path(__file__).resolve().parents[1]
SNAPSHOT = ROOT / 'docs/upstream/hok-industry-update-20261110'
LOCK_PATH = ROOT / 'tools/hok_industry_update_lock.json'
FOCUS = 'common/national_focus/korea.txt'
DECISIONS = 'common/decisions/HOK_KOR_industry_expansion.txt'
ENGLISH = 'localisation/english/HOK_KOR_industry_expansion_l_english.yml'
KOREAN = 'localisation/korean/HOK_KOR_industry_expansion_l_korean.yml'
PATHS = frozenset((FOCUS, DECISIONS, ENGLISH, KOREAN))
FOCUS_IDS = ('KOR_northern_development', 'KOR_southern_development',
             'KOR_central_region_development', 'KOR_gyeongbu_expressway',
             'KOR_gyeongui_expressway', 'HOK_KOR_pyeongan_machine_workshops',
             'HOK_KOR_chungcheong_supplier_network', 'HOK_KOR_gyeongsang_export_workshops')
STATE_MAP = {1028:918, 1029:1144, 1030:920, 1031:1145, 1082:919, 1083:917,
             1084:1146, 1085:1147, 1086:1148, 1087:1149, 1088:1150,
             1089:1151, 1090:1152, 1091:1153}
ROW = re.compile(r'(?m)^([ \t]*([A-Za-z0-9_.-]+):\d*[ \t]+")((?:[^"\\\r\n]|\\[^\r\n])*)("[^\r\n]*)$')

#20261111_kpopmodder: Keep the subsequent two-line nuclear reward separate from the immutable industry contract.
FISSION_LOCK_PATH = ROOT / 'tools/hok_fission_update_lock.json'
FISSION_SNAPSHOT = ROOT / 'docs/upstream/hok-fission-update-20261111'


