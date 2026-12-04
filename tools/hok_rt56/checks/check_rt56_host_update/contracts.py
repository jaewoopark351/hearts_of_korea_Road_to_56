#20261203_kpopmodder: Preserve check_rt56_host_update contracts in the legacy public namespace.
#!/usr/bin/env python3
"""Independently inspect the four-file RT56 manifest196 host adaptation.

Only the recorded source/AST contracts are checked. This tool never calls the
host-update generator, changes files, launches HOI4, or proves runtime behavior.
The old manifest755 locks remain historical inputs beneath this final layer.
"""
from __future__ import annotations

import argparse
from collections import Counter
import csv
import hashlib
import io
import json
from pathlib import Path
import re

from check_upstream_content import Entry, Inspector, RT56_ROOT, children, one, parse, scalar, select, walk


#20261108_kpopmodder: Check current host preservation independently of the four rebase transformations.
ROOT = Path(__file__).resolve().parent.parent
SNAPSHOT = "docs/upstream/rt56-host-update-20261108"
LOCK = "tools/rt56_host_update_lock.json"
PREVIOUS_MANIFEST = "7553774178744855191"
CURRENT_MANIFEST = "1963361040482473746"
BOOKMARK = "common/bookmarks/the_gathering_storm.txt"
MIO = "common/military_industrial_organization/organizations/00_generic_organization.txt"
SEA = "common/on_actions/14_sea_on_actions.txt"
JAP = "history/countries/JAP - Japan.txt"
KOREAN_MIO = "common/military_industrial_organization/organizations/KOR_organization.txt"
CIVIC = "events/HOK_KOR_civic_events.txt"
PATHS = {BOOKMARK, MIO, SEA, JAP}
KOREAN_STATES = {525, 527, 917, 918, 919, 920, 1144, 1145, 1146, 1148, 1149, 1150, 1151, 1152, 1153}
# The inherited resistance-DM selector deliberately excludes Gyeonggi525.
SEA_STATES = KOREAN_STATES - {525}
HOST_KOREAN_HISTORY = {525, 527, 917, 918, 919, 920}


