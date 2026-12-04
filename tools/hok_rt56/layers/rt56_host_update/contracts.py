#20261203_kpopmodder: Preserve rt56_host_update contracts in the legacy public namespace.
#!/usr/bin/env python3
"""Reproduce the explicitly reviewed RT56 November host transition.

Older layer locks remain historical contracts. Only exact registered physical
inputs and intermediate/final bytes may cross this separately pinned layer.
"""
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

#20261108_kpopmodder: Keep the Steam host update separate from the HOK content update.
ROOT = Path(__file__).resolve().parents[1]
LOCK_PATH = ROOT / 'tools/rt56_host_update_lock.json'
SNAPSHOT = ROOT / 'docs/upstream/rt56-host-update-20261108'
RT56 = Path(r'C:\Program Files (x86)\Steam\steamapps\workshop\content\394360\820260968')
BOOKMARK = 'common/bookmarks/the_gathering_storm.txt'
MIO = 'common/military_industrial_organization/organizations/00_generic_organization.txt'
SEA = 'common/on_actions/14_sea_on_actions.txt'
JAP = 'history/countries/JAP - Japan.txt'
PATHS = frozenset((BOOKMARK, MIO, SEA, JAP))
CIVIC = 'events/HOK_KOR_civic_events.txt'


