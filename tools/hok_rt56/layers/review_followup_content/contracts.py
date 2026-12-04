#20261203_kpopmodder: Preserve review_followup_content contracts in the legacy public namespace.
"""Apply the bounded civic numeric-display repair to caller-supplied bytes.

This module has no filesystem, live-source or lock reads. Its caller owns exact
input/output fingerprints, output writes and the final-layer history contract.
"""

from __future__ import annotations


#20261109_kpopmodder: Expose only guarded legacy civic deltas while retaining their commands and saved-state lifecycle.
EFFECTS_PATH = "common/scripted_effects/HOK_KOR_civic_effects.txt"
LOCALE_PATHS = (
    "localisation/english/HOK_KOR_civic_state_l_english.yml",
    "localisation/korean/HOK_KOR_civic_state_l_korean.yml",
)
CIVIC_NUMERIC_PATHS = (EFFECTS_PATH, *LOCALE_PATHS)
CHAEBOL_CHANGE_KEY = "HOK_KOR_chaebol_influence_change_tt"
CHAEBOL_CHANGE_VALUE = "$HOK_KOR_chaebol_influence$: $RIGHT|=0$"
_NOTE = "#20261109_kpopmodder: Display guarded legacy civic changes without changing values, order or once-only registration."
_LOCALE_NOTE = "#20261109_kpopmodder: Name the signed chaebol influence change without assigning a positive or negative policy judgement."

_COOPERATION = """HOK_KOR_legacy_cooperation_adjustment = {
\tHOK_KOR_initialize_civic_system = yes
\tif = {
\t\tlimit = { tag = KOR NOT = { has_country_flag = HOK_KOR_legacy_cooperation_registered } }
\t\tadd_to_variable = { HOK_KOR_chaebol_influence = 10 }
\t\tadd_to_variable = { HOK_KOR_procurement_corruption = 5 }
\t\tadd_to_variable = { HOK_KOR_institutional_capture = 5 }
\t\tset_country_flag = HOK_KOR_legacy_cooperation_registered
\t\tHOK_KOR_sync_civic_state = yes
\t}
}"""
_TAMING = """HOK_KOR_legacy_taming_adjustment = {
\tHOK_KOR_initialize_civic_system = yes
\tif = {
\t\tlimit = { tag = KOR NOT = { has_country_flag = HOK_KOR_legacy_taming_registered } }
\t\tadd_to_variable = { HOK_KOR_chaebol_influence = -10 }
\t\tadd_to_variable = { HOK_KOR_civic_influence = 5 }
\t\tadd_to_variable = { HOK_KOR_procurement_corruption = -5 }
\t\tset_country_flag = HOK_KOR_legacy_taming_registered
\t\tHOK_KOR_sync_civic_state = yes
\t}
}"""
_HUNKS = (
    (_COOPERATION, (
        ("HOK_KOR_chaebol_influence", "10", CHAEBOL_CHANGE_KEY),
        ("HOK_KOR_procurement_corruption", "5", "HOK_KOR_procurement_corruption_change_tt"),
        ("HOK_KOR_institutional_capture", "5", "HOK_KOR_institutional_capture_change_tt"),
    )),
    (_TAMING, (
        ("HOK_KOR_chaebol_influence", "-10", CHAEBOL_CHANGE_KEY),
        ("HOK_KOR_civic_influence", "5", "HOK_KOR_civic_influence_change_tt"),
        ("HOK_KOR_procurement_corruption", "-5", "HOK_KOR_procurement_corruption_change_tt"),
    )),
)
_EXISTING_DISPLAY_VALUES = {
    "HOK_KOR_civic_influence_change_tt": "$HOK_KOR_civic_influence$: $RIGHT|+=0$",
    "HOK_KOR_institutional_capture_change_tt": "$HOK_KOR_institutional_capture$: $RIGHT|-=0$",
    "HOK_KOR_procurement_corruption_change_tt": "$HOK_KOR_procurement_corruption$: $RIGHT|-=0$",
}


