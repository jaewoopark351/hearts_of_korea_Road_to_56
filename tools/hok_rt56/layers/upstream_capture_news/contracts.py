#20261203_kpopmodder: Preserve upstream_capture_news contracts in the legacy public namespace.
#!/usr/bin/env python3
"""Reproduce three reviewed Korean city-capture news triggers on the RT56 map."""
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

ROOT = Path(__file__).resolve().parents[1]
SNAPSHOT = ROOT / 'docs/upstream/hok-capture-news-update-20261112'
LOCK_PATH = ROOT / 'tools/hok_capture_news_update_lock.json'
EVENTS = 'events/NewsEvents_KOR.txt'
PATHS = frozenset((EVENTS,))
IDS = ('newsk.22', 'newsk.23', 'newsk.24')


