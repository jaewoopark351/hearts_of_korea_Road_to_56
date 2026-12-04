#20261203_kpopmodder: Preserve korean_state_split contracts in the legacy public namespace.
#!/usr/bin/env python3
"""Reproduce the reviewed Korean state split over the recorded RT56 port base.

Frozen inputs, current host fingerprints and final output hashes are separate.
No live donor, user profile, test directory or Workshop file is ever written.
"""
from __future__ import annotations

import argparse
from collections import Counter
from functools import lru_cache
import hashlib
import json
from pathlib import Path
import re
import sys

#20261107_kpopmodder: Keep the six-region migration as an independently reversible final integration layer.
ROOT = Path(__file__).resolve().parents[1]
SNAPSHOT = ROOT / 'docs/upstream/hok-state-split-20261107'
LOCK_PATH = ROOT / 'tools/hok_state_split_lock.json'
RT56 = Path(r'C:\Program Files (x86)\Steam\steamapps\workshop\content\394360\820260968')
VANILLA = Path(r'C:\Program Files (x86)\Steam\steamapps\common\Hearts of Iron IV')
PROVINCES = {n: n + 121 for n in range(13414,13448)}
OLD_STATES = {1028:918,1029:1144,1030:920,1031:1145,1082:919,1083:917,1084:1146,1085:1147}
NEW_STATES = {1086:1148,1087:1149,1088:1150,1089:1151,1090:1152,1091:1153}
SPLIT_PARENTS = {527,917,918,919,920,1145}
KOREAN_BEFORE = {525,527,917,918,919,920,1144,1145,1146}
KOREAN_AFTER = KOREAN_BEFORE | set(NEW_STATES.values())
STATE_NAMES = {527:'527-North Korea.txt',917:'917-Hwanghae.txt',918:'918-Hamgyong.txt',919:'919-Jeolla.txt',920:'920-Gyeongsang.txt',1145:'1145-Chungcheong.txt',1148:'1148-Gyeongsangnam.txt',1149:'1149-Chungcheongbuk.txt',1150:'1150-Jeollanam.txt',1151:'1151-Pyeonganbuk.txt',1152:'1152-Hamgyeongbuk.txt',1153:'1153-Hwanghaebuk.txt'}
_NUMBER = re.compile(rb'(?<![A-Za-z0-9_.])-?\d+(?![A-Za-z0-9_.])')

def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest().upper()

@lru_cache(maxsize=1)
def lock() -> dict:
    data=json.loads(LOCK_PATH.read_text(encoding='utf-8'))
    if data['format'] != 1 or data['source_commit'] != '0d73d49726abbfa435c73f1bf8cc24d4a5af014b':
        raise ValueError('unreviewed Korean state-split source')
    if {int(k):v for k,v in data['new_state_ids'].items()} != NEW_STATES:
        raise ValueError('state-split persistent IDs changed')
    return data

def state_mapping() -> dict[int,int]:
    return {**PROVINCES,**OLD_STATES,**NEW_STATES}

def _frozen(group: str, relative: str, expected: str | None = None) -> bytes:
    path=(SNAPSHOT/group/relative).resolve()
    path.relative_to(SNAPSHOT.resolve())
    data=path.read_bytes()
    if expected and sha(data) != expected:
        raise ValueError(f'state-split frozen input drift: {group}/{relative}')
    return data

def read_before(relative: str) -> bytes:
    return _frozen('before',relative,lock()['sources'][relative]['before_sha256'])

def read_after(relative: str) -> bytes:
    return _frozen('runtime',relative,lock()['sources'][relative]['after_sha256'])

def compat_before(relative: str) -> bytes:
    return _frozen('compat_before',relative,lock()['compat_inputs'][relative]['sha256'])

