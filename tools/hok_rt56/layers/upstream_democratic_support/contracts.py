#20261203_kpopmodder: Preserve upstream_democratic_support contracts in the legacy public namespace.
#!/usr/bin/env python3
"""Reproduce the selected democratic support, intelligence and Shandong port."""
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

#20261120_kpopmodder: Keep the reviewed democratic module terminal, reproducible and reversible over the existing RT56 port.
ROOT = Path(__file__).resolve().parents[1]
SNAPSHOT = ROOT / 'docs/upstream/hok-democratic-support-20261120'
LOCK_PATH = ROOT / 'tools/hok_democratic_support_lock.json'
MAPPING_PATH = ROOT / 'docs/data/HOK_KOREAN_CHINESE_GOVERNMENT_RT56_MAPPING.json'
FOCUS = 'common/national_focus/korea.txt'
DECISIONS = 'common/decisions/KOR_decision.txt'
AI = 'common/ai_strategy_plans/KOR_historical_strategy_plan.txt'
HISTORY = 'history/countries/KCH - Korean China.txt'
JAPANESE_EFFECTS = 'common/scripted_effects/HOK_KOR_democratic_intelligence_effects.txt'
JAPANESE_NONLEADER_ADAPTATION = '2026-11-20-japanese-nonleader-faction-route-v1'
JAPANESE_PRE_ADAPTATION_SHA256 = 'F2A255FB9AB4194B9E24AB908B0CD8F20BE6C1CE973AE0A4F4FF83D86D72D1F6'
ENGLISH = 'localisation/english/korea_focus_l_english.yml'
KOREAN = 'localisation/korean/korea_focus_l_korean.yml'
OLD = frozenset((FOCUS, DECISIONS, AI, HISTORY, ENGLISH, KOREAN))
PATHS = OLD | frozenset((
    'common/characters/HOK_KCH_characters.txt',
    'common/decisions/HOK_KOR_democratic_support.txt',
    'common/decisions/categories/HOK_KOR_democratic_support.txt',
    'common/ideas/HOK_KOR_democratic_intelligence.txt',
    'common/scripted_effects/HOK_KOR_chinese_government_effects.txt',
    'common/scripted_effects/HOK_KOR_democratic_intelligence_effects.txt',
    'common/scripted_triggers/HOK_KOR_chinese_democratic_support_triggers.txt',
    'common/scripted_triggers/HOK_KOR_chinese_government_state_triggers.txt',
    'interface/HOK_KOR_democratic_support_intelligence.gfx',
    'interface/HOK_KOR_democratic_support_intelligence_shine.gfx',
    *(f'localisation/{language}/HOK_KOR_{topic}_l_{language}.yml'
      for language in ('english', 'korean')
      for topic in ('chinese_government', 'democratic_intelligence', 'democratic_support')),
    'gfx/interface/decisions/HOK_KOR/democratic_support/category.dds',
    'gfx/interface/decisions/HOK_KOR/democratic_support/support_democracy_in_china.dds',
    'gfx/interface/decisions/HOK_KOR/democratic_support/support_democracy_in_japan.dds',
    'gfx/interface/goals/HOK_KOR/democratic_intelligence/secret_intelligence_service.dds',
    'gfx/interface/goals/HOK_KOR/democratic_intelligence/shine_overlay.dds',
    'gfx/interface/ideas/HOK_KOR/democratic_intelligence/secret_intelligence_service.dds',
))
CHANGED_FOCUSES = ('KOR_invite_china', 'KOR_support_for_democracy_in_china',
    'KOR_overthrow_the_chinese_dictators', 'KOR_invite_japan',
    'KOR_support_for_democracy_in_japan', 'KOR_minshu_ikki')
NEW_FOCUS = 'HOK_KOR_expand_secret_intelligence_service'
NOTE = '#20261120_kpopmodder: Integrate democratic support, intelligence and Shandong with RT56 geography.'


