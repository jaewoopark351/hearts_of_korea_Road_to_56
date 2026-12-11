#20261203_kpopmodder: Preserve validate_port contracts in the legacy public namespace.
#!/usr/bin/env python3
"""Run the reproducible, read-only static gate for the HOK–RT56 port.

This validator does not launch Hearts of Iron IV and therefore cannot prove
engine parsing, launcher load order, gameplay behavior, or localisation UI.
"""

from __future__ import annotations

import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
EXPECTED_COMPAT_REMOTE_FILE_ID = "3796816200"

GENERATOR_CHECKS = (
    #20261211_kpopmodder: Check raw AI artwork, local bindings and provenance before unchanged historical artwork/gameplay gates.
    ("Selected continuation AI artwork", "upstream_continuation_icons.py", "--check"),
    ("Selected continuation artwork provenance", "upstream_continuation_icons.py", "--ledger-check"),
    #20261210_kpopmodder: Check the current submarine history registration before exact historical ancestor checks.
    ("Korean submarine history registration", "upstream_submarine_history.py", "--check"),
    ("Korean submarine history provenance", "upstream_submarine_history.py", "--ledger-check"),
    #20261209_kpopmodder: Check the one-key bilingual naval narrative before exact historical ancestor checks.
    ("Korean submarine procurement narrative", "upstream_submarine_lore.py", "--check"),
    ("Korean submarine narrative provenance", "upstream_submarine_lore.py", "--ledger-check"),
    #20261209_kpopmodder: Prove the raw hundred-submarine successor and scoped provenance before historical checks.
    ("Korean hundred-submarine reinforcements", "upstream_submarine_update.py", "--check"),
    ("Korean submarine reinforcement provenance", "upstream_submarine_update.py", "--ledger-check"),
    #20261206_kpopmodder: Check the explicitly authorised 24-description English successor independently of earlier language contracts.
    ("Manchurian English text alignment", "english_manchurian_alignment.py", "--check"),
    ("Manchurian English text provenance", "english_manchurian_alignment.py", "--ledger-check"),
    #20261206_kpopmodder: Prove current four-file prose and scoped provenance before reversing them for unchanged historical checks.
    ("Selected Korean narrative prose", "upstream_prose_update.py", "--check"),
    ("Selected narrative prose provenance", "upstream_prose_update.py", "--ledger-check"),
    #20261205_kpopmodder: Prove the current English alignment before exact historical ancestor checks.
    ("Reviewed English alignment", "english_alignment.py", "--check"),
    ("Reviewed English alignment provenance", "english_alignment.py", "--ledger-check"),
    #20261205_kpopmodder: Check the exact ideological successor and its provenance before every unchanged historical gate.
    ("Korean ideological rewards and callups", "upstream_ideological_update.py", "--check"),
    ("Korean ideological update provenance", "upstream_ideological_update.py", "--ledger-check"),
    #20261205_kpopmodder: Check raw December outputs independently before any bounded ancestor reconstruction.
    ("Korean December arsenal and submarine update", "upstream_december_update.py", "--check"),
    ("Korean December update provenance", "upstream_december_update.py", "--ledger-check"),
    #20261120_kpopmodder: Prove the raw democratic module before any exact historical projection.
    ("Korean democratic support and Shandong", "upstream_democratic_support.py", "--check"),
    #20261114_kpopmodder: Check raw commander unlocks and legacy guards before any historical projection.
    ("Korean commander focus unlocks", "upstream_commanders.py", "--check"),
    #20261112_kpopmodder: Check the raw Korean recruitment portraits and random-name pool before historical projection.
    ("Korean recruitment portraits and random names", "upstream_scientists.py", "--check"),
    #20261112_kpopmodder: Verify the raw RT56 city-news targets before projecting their historical ancestor.
    ("Korean city capture news", "upstream_capture_news.py", "--check"),
    #20261111_kpopmodder: Check the bilateral module before exact historical projections preserve all previous gates.
    ("Korean-American defense sharing", "upstream_us_defense.py", "--check"),
    #20261110_kpopmodder: Verify the bounded bilingual equipment overrides before accepting their exact duplicate pairs.
    ("Korean equipment localisation overrides", "korean_equipment_localisation.py", "--check"),
    #20261110_kpopmodder: Validate the raw industry update before older gates project its exact historical ancestor.
    ("November regional industry update", "upstream_industry_update.py", "--check"),
    #20261109_kpopmodder: Prove final English terminology before older contracts project its exact ancestor.
    ("English terminology contracts", "english_terminology.py", "--check"),
    #20261109_kpopmodder: Check raw repaired bytes independently before older contracts use exact historical projection.
    ("review follow-up raw contracts", "check_review_followup.py", "--check"),
    ("review follow-up deterministic outputs", "review_followup.py", "--check"),
    #20261108_kpopmodder: Audit the current Steam host separately from immutable older HOK contracts.
    ("RT56 November host transition", "rt56_host_update.py", "--check"),
    ("RT56 November host preservation", "check_rt56_host_update.py", "--check"),
    #20261108_kpopmodder: Validate raw new content before exact historical reversals hide it from prior contracts.
    ("November HOK content outputs", "upstream_content_update.py", "--check"),
    ("November HOK content contracts", "check_upstream_content.py", "--check"),
    #20261107_kpopmodder: Verify raw final split outputs before auditing historical contracts through exact reversal.
    ("Korean 15-state integration", "korean_state_split.py", "--check"),
    # [2026-09-22]_kpopmodder: Audit the immutable donor overlay before any derived output gate.
    ("audited HOK source snapshot", "source_snapshot.py", "--check"),
    ("map synthesis", "build_rt56_map.py", "--check"),
    #20261011_kpopmodder: Check scoped building synthesis even when unrelated host railway drift blocks the full map gate.
    ("Korean building placements", "build_rt56_map.py", "--check", "--buildings-only"),
    ("shared overrides", "build_shared_overrides.py", "--check"),
    ("East Asia overrides", "build_east_asia_overrides.py", "--check"),
    ("HOK-first Korean assets", "build_korean_assets.py", "--check"),
    ("RT56-owned pruning", "prune_rt56_owned_files.py", "--check"),
    ("Korea-only pruning", "prune_non_korean_content.py", "--check"),
    ("HOK ID migration", "migrate_hok_ids.py", "--list"),
    ("doctrine migration", "migrate_doctrines.py", "--check"),
    ("Korean focus update", "build_korean_focus_update.py", "--check"),
    #20261020_kpopmodder: Enforce final English bytes, RT56-only keys and protected tokens independently of historical Korean contracts.
    ("English translation import", "source_snapshot.py", "--english-check"),
    ("Korean expansion contracts", "check_korean_focus_update.py", "--check"),
    # [2026-09-23]_kpopmodder: Keep new policies, images, regions and mutation detection under a separate gate.
    ("Korean second-wave contracts", "check_korean_second_wave.py", "--check"),
    #20261012_kpopmodder: Validate the new civic layer independently of unrelated historical preservation failures.
    ("Korean civic contracts", "check_korean_second_wave.py", "--civic-check"),
    #20261020_kpopmodder: Check the temporary shipbuilding policy and deliberate permanent output increase separately.
    ("Emergency shipbuilding contracts", "check_korean_second_wave.py", "--shipbuilding-check"),
    #20261031_kpopmodder: Check native Korean DLC features independently of historical host-source drift.
    ("Korean DLC feature contracts", "check_korean_second_wave.py", "--feature-check"),
    #20261101_kpopmodder: Enforce the independent placement-only compaction without changing historical gameplay contracts.
    ("Korean democratic layout contracts", "check_korean_second_wave.py", "--democratic-layout-check"),
    ("Korean resource prospecting", "build_integration_manifest.py", "--check", "--resource-prospecting-only"),
    ("Korean state-split provenance", "build_integration_manifest.py", "--check", "--state-split-only"),
    # [2026-09-23]_kpopmodder: Include the selected second-wave files and their immutable provenance.
    #20261003_kpopmodder: Include the six reviewed material-cycle additions in the provenance gate.
    ("audited integration manifest", "build_integration_manifest.py", "--check"),
)

SCRIPT_SUFFIXES = {".txt", ".gfx", ".asset", ".gui"}
SCRIPT_ROOTS = (
    "common",
    "events",
    "gfx",
    "history",
    "interface",
    "music",
    "portraits",
    "sound",
)

# The line-oriented global map databases are checked by build_rt56_map.py.
# Only Paradox-script strategic-region files need the generic structure scan.
EXTRA_SCRIPT_ROOTS = ("map/strategicregions",)

EXPECTED_COMPAT_STATE_IDS = {
    525,
    527,
    528,
    917,
    918,
    919,
    920,
    1144,
    1145,
    1146,
    1147,
    #20261107_kpopmodder: Reserve the six collision-audited Korean successor IDs.
    1148, 1149, 1150, 1151, 1152, 1153,
}

RT56_MANCHURIA_SPLIT_STATE_IDS = frozenset(range(941, 948))
MANCHURIA_STATE_IDS = frozenset((716, 745, 328, 717, 714, 761, 715, 610)) | (
    RT56_MANCHURIA_SPLIT_STATE_IDS
)
#20261107_kpopmodder: Preserve the mainland acquisition predicate across both children of each split region.
KOREA_CONTROL_STATE_IDS = frozenset((919, 918, 525, 1144, 1145, 920, 527, 917, 1148, 1149, 1150, 1151, 1152, 1153))
ACQUISITION_CONTROL_STATE_IDS = MANCHURIA_STATE_IDS | KOREA_CONTROL_STATE_IDS

LEGACY_HOK_STATE_IDS = (1028, 1029, 1030, 1031, 1082, 1083, 1084, 1085)

BANNED_TOKEN_PATTERNS = {
    "original Workshop upload identity": re.compile(r"(?<![0-9])2898629778(?![0-9])"),
    "donor Workshop upload identity": re.compile(r"(?<![0-9])3793992662(?![0-9])"),
    "obsolete HOK achievement namespace": re.compile(
        r"(?<![A-Za-z0-9_])HoK_achievements_2898629778(?![A-Za-z0-9_])"
    ),
    "removed equipment ID": re.compile(
        r"(?<![A-Za-z0-9_])supersonic_fighter_equipment_1(?![A-Za-z0-9_])"
    ),
    "retired RT56 transport technology": re.compile(
        r"(?<![A-Za-z0-9_])(?:bba_early_transport_plane|early_transport_plane)"
        r"(?![A-Za-z0-9_])"
    ),
    "stale Kim Gu character ID": re.compile(
        r"(?<![A-Za-z0-9_])KOR_kim_gu(?![A-Za-z0-9_])"
    ),
    "missing RT56 focus ID": re.compile(
        r"(?<![A-Za-z0-9_])KOR_cement_monarchic_rule(?![A-Za-z0-9_])"
    ),
    "invalid division-name casing": re.compile(
        r"(?<![A-Za-z0-9_])KOR_Inf_01(?![A-Za-z0-9_])"
    ),
    "invalid ship type casing": re.compile(
        r"(?<![A-Za-z0-9_])Light_cruiser(?![A-Za-z0-9_])"
    ),
    "removed FIN challenge flag": re.compile(
        r"(?<![A-Za-z0-9_])fin_finnppong_option_enabled(?![A-Za-z0-9_])"
    ),
    "removed FIN/MON/SIB rule localisation": re.compile(
        r"(?<![A-Za-z0-9_])(?:FINNPPONG|MONGPPONG|SIBBPPONG)[A-Za-z0-9_]*(?![A-Za-z0-9_])"
    ),
    "removed MON country-name override": re.compile(
        r"(?m)^[ \t]*MON_(?:fascism|democratic|neutrality|communism)(?:_DEF)?:[0-9]+"
    ),
    "removed orphan Japan cosmetic tag": re.compile(
        r"(?<![A-Za-z0-9_])JAP_(?:yamato_kyowakoku|daiwa_mingoku|fuso_gasshukoku)(?:_DEF|_ADJ)?(?![A-Za-z0-9_])"
    ),
    "removed orphan RAJ cosmetic tag": re.compile(
        r"(?<![A-Za-z0-9_])RAJ_bharat_democratic(?![A-Za-z0-9_])"
    ),
    "removed unregistered Japan music": re.compile(
        r"(?<![A-Za-z0-9_])Minshu_ikki(?![A-Za-z0-9_])"
    ),
    "removed orphan Japan GFX": re.compile(
        r"(?<![A-Za-z0-9_])(?:GFX_focus_JAP_(?:proclaim_the_republic|oppose_peace_preservation_law|integrate_nanyo_gunto|joint_staff_office|demand_sagaren|free_election_in_taiwan|memories_of_taisho_democracy|purge_the_militarists|rok_jpn_free_trade_agreement|develop_home_island)(?:_shine)?|GFX_idea_jap_(?:joint_staff_office|tachikawa)|GFX_report_event_(?:jap_fuse_tatsuji|japanese_people_protest)|GFX_Portrait_JAP_(?:japanese_national_liberation_committee|tatsuji_fuse|tadamichi_kuribayashi(?:_small)?|sigesaburo_miyazaki(?:_small)?|shin_yoshida(?:_small)?|mitsumasa_yonai_navy(?:_small)?|masatomi_kimura(?:_small)?|renya_mutaguchi(?:_small)?))(?![A-Za-z0-9_])"
    ),
    "removed orphan Japan traits": re.compile(
        r"(?<![A-Za-z0-9_])(?:JAP_japanese_national_liberation_committee_trait|JAP_champion)(?![A-Za-z0-9_])"
    ),
    "removed orphan Korea/Japan GFX": re.compile(
        r"(?<![A-Za-z0-9_])(?:GFX_decision_cat_jap_unite_karafuto|GFX_report_event_jap_rok_jpn_talks|GFX_focus_KOR_japanese_trade(?:_shine)?)(?![A-Za-z0-9_])"
    ),
    "removed FIN challenge news event": re.compile(
        r"(?<![A-Za-z0-9_.])newsk\.27(?:\.[A-Za-z0-9_]+)?(?![A-Za-z0-9_.])"
    ),
    "removed FIN challenge news picture": re.compile(
        r"(?<![A-Za-z0-9_])GFX_newsk_event_022(?![A-Za-z0-9_])"
    ),
    "removed dead Japan-news event": re.compile(
        r"(?<![A-Za-z0-9_.])newsj\.[1-4](?:\.[A-Za-z0-9_]+)?(?![A-Za-z0-9_.])"
    ),
    "empty event-picture token": re.compile(
        r"(?m)^[ \t]*picture[ \t]*=[ \t]*GFX_[ \t]*(?:#.*)?\r?$"
    ),
}

HOK_EVENT_FILES = (
    "events/korea.txt",
    "events/NewsEvents_KOR.txt",
    "events/HoK_ragnarok.txt",
    # [2026-09-22]_kpopmodder: Include the six consent-based expansion events in asset/localisation closure.
    "events/HOK_KOR_democratic_expansion.txt",
)

RT56_ROOT = Path(
    r"C:\Program Files (x86)\Steam\steamapps\workshop\content\394360\820260968"
)
VANILLA_ROOT = Path(
    r"C:\Program Files (x86)\Steam\steamapps\common\Hearts of Iron IV"
)


