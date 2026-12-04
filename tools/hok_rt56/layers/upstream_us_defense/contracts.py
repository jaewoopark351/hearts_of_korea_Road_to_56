#20261203_kpopmodder: Preserve upstream_us_defense contracts in the legacy public namespace.
#!/usr/bin/env python3
"""Reproduce the reviewed Korean-American defence-sharing update over the RT56 port."""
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

#20261111_kpopmodder: Preserve earlier port bytes while integrating the author's bilateral defence module.
ROOT = Path(__file__).resolve().parents[1]
SNAPSHOT = ROOT / 'docs/upstream/hok-us-defense-update-20261111'
LOCK_PATH = ROOT / 'tools/hok_us_defense_update_lock.json'
FOCUS, EVENTS = 'common/national_focus/korea.txt', 'events/korea.txt'
ENGLISH = 'localisation/english/HOK_KOR_us_defense_l_english.yml'
OLD = frozenset((FOCUS, EVENTS))
PATHS = OLD | frozenset((
    'common/ideas/HOK_KOR_us_defense_ideas.txt',
    'common/scripted_effects/HOK_KOR_us_defense_effects.txt',
    'common/scripted_triggers/HOK_KOR_us_defense_triggers.txt',
    'events/HOK_KOR_us_defense_events.txt',
    'interface/HOK_KOR_us_defense_event_pictures.gfx',
    'interface/HOK_KOR_us_defense_ideas.gfx', ENGLISH,
    'localisation/korean/HOK_KOR_us_defense_l_korean.yml',
    *(f'gfx/event_pictures/HOK_KOR/us_defense/{name}.dds' for name in
      ('us_defense_talks', 'us_defense_agreement_news', 'us_defense_dominion', 'us_defense_dominion_news')),
    *(f'gfx/interface/ideas/HOK_KOR/us_defense/HOK_KOR_{name}_{tier}.dds'
      for name in ('us_defense_cost_sharing', 'korean_defense_contribution') for tier in (1, 2)),
))


