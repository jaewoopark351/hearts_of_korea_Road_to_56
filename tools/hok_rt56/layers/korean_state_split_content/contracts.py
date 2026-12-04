#20261203_kpopmodder: Preserve korean_state_split_content contracts in the legacy public namespace.
#!/usr/bin/env python3
"""Replay the reviewed Korean state-split delta over existing port outputs.

The donor snapshots supply a delta, never a replacement for the compatibility
tree.  All untouched bytes, including earlier RT56/English integration, stay in
the caller's input.  This module does not write files or inspect the live donor.
"""

from __future__ import annotations

import difflib
import re
from typing import Callable


#20261107_kpopmodder: Apply only frozen state-split hunks after prior Korean port layers.
_CONTENT_PATHS = (
    "common/achievements/HoK_achievements.txt",
    "common/ai_strategy/KOR.txt",
    "common/decisions/HOK_KOR_industry_expansion.txt",
    "common/decisions/HOK_KOR_resource_prospecting.txt",
    "common/decisions/KOR_decision.txt",
    "common/national_focus/korea.txt",
    "common/on_actions/gookppong_middle_power_on_actions.txt",
    "common/on_actions/gookppong_on_actions.txt",
    "common/scripted_effects/HOK_KOR_research_network_effects.txt",
    "events/korea.txt",
    "history/units/KOR_1936_air_bba.txt",
    "history/units/KOR_1936_air_legacy.txt",
    "history/units/gookppong_middle_power_KOR_air_bba.txt",
    "history/units/gookppong_middle_power_KOR_air_legacy.txt",
    "localisation/english/HOK_KOR_industry_expansion_l_english.yml",
    "localisation/korean/HOK_KOR_industry_expansion_l_korean.yml",
)
_LOCALE_PATHS = (
    "localisation/english/HOK_KOR_state_split_l_english.yml",
    "localisation/korean/HOK_KOR_state_split_l_korean.yml",
)
_NUMBER = re.compile(r"(?<![A-Za-z0-9_.])-?\d+(?![A-Za-z0-9_.])")
_ROW = re.compile(r'(?m)^([ \t]*([A-Za-z0-9_]+):0 ")([^\r\n]*)("[ \t]*\n?)$')
_INDUSTRY_NOTE = "#20261107_kpopmodder: Name the successor receiving construction and retain whole-region ownership/control cancellation.\n"
_CANCELLATION = "Cancelled if ownership or full control of the state is lost, if no building slots remain or if Korea capitulates."
_ENGLISH_EDITS = {
    "HOK_KOR_pyeongan_industry_project_desc": (
        ("military factory in Pyeongan.", "military factory in South Pyeongan."),
        (_CANCELLATION, "Cancelled if ownership or full control of either North or South Pyeongan is lost, if no building slots remain in South Pyeongan or if Korea capitulates."),
    ),
    "HOK_KOR_chungcheong_industry_project_desc": (
        ("civilian factory in Chungcheong.", "civilian factory in South Chungcheong."),
        (_CANCELLATION, "Cancelled if ownership or full control of either North or South Chungcheong is lost, if no building slots remain in South Chungcheong or if Korea capitulates."),
    ),
    "HOK_KOR_gyeongsang_shipbuilding_project_desc": (
        ("Requires building space in the coastal state of Gyeongsang.", "Requires building space in coastal South Gyeongsang."),
        ("§G1§! dockyard.", "§G1§! dockyard in South Gyeongsang."),
        (_CANCELLATION, "Cancelled if ownership or full control of either North or South Gyeongsang is lost, if no building slots remain in South Gyeongsang or if Korea capitulates."),
    ),
}
_ENGLISH_NAMES = {
    "HOK_KOR_STATE_1030": ("경상북도", "North Gyeongsang"),
    "HOK_KOR_STATE_1086": ("경상남도", "South Gyeongsang"),
    "HOK_KOR_STATE_1031": ("충청남도", "South Chungcheong"),
    "HOK_KOR_STATE_1087": ("충청북도", "North Chungcheong"),
    "HOK_KOR_STATE_1082": ("전라북도", "North Jeolla"),
    "HOK_KOR_STATE_1088": ("전라남도", "South Jeolla"),
    "HOK_KOR_STATE_527": ("평안남도", "South Pyeongan"),
    "HOK_KOR_STATE_1089": ("평안북도", "North Pyeongan"),
    "HOK_KOR_STATE_1028": ("함경남도", "South Hamgyeong"),
    "HOK_KOR_STATE_1090": ("함경북도", "North Hamgyeong"),
    "HOK_KOR_STATE_1083": ("황해남도", "South Hwanghae"),
    "HOK_KOR_STATE_1091": ("황해북도", "North Hwanghae"),
}


