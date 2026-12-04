#20261203_kpopmodder: Preserve upstream_content_update contracts in the legacy public namespace.
#!/usr/bin/env python3
"""Reproduce the November HOK content delta over the audited 15-state port.

This final layer never writes donor, host, cache or user-profile files. Historical
validators may reverse only its exact locked final bytes; raw outputs have their
own independent gate. No engine/runtime claims are made by this builder.
"""
from __future__ import annotations

import argparse
from collections import Counter
from functools import lru_cache
import csv
import hashlib
import io
import json
from pathlib import Path
import re
import sys

#20261108_kpopmodder: Keep CNDP, display repairs and host-aware references in a separately pinned reversible layer.
ROOT = Path(__file__).resolve().parents[1]
SNAPSHOT = ROOT / 'docs/upstream/hok-content-update-20261108'
LOCK_PATH = ROOT / 'tools/hok_upstream_content_lock.json'
RT56 = Path(r'C:\Program Files (x86)\Steam\steamapps\workshop\content\394360\820260968')
VANILLA = Path(r'C:\Program Files (x86)\Steam\steamapps\common\Hearts of Iron IV')

