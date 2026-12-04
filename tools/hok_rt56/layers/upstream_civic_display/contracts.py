#20261203_kpopmodder: Preserve upstream_civic_display contracts in the legacy public namespace.
"""Replay the reviewed 2026-11-08 civic display delta over existing port bytes.

The caller supplies the frozen donor runtime root. This module never writes
runtime files, reads the live donor, or changes gameplay and saved identifiers.
"""

from __future__ import annotations

import difflib
import hashlib
from pathlib import Path
import re


#20261108_kpopmodder: Keep civic display metadata separate from prior gameplay and English integration layers.
_NUMERIC_NOTE = "#20261108_kpopmodder: Expose existing civic numeric conditions and effects without changing their execution."
_SYNC_NOTE = "#20261108_kpopmodder: Hide derived spirit synchronisation text while preserving the existing call and effect order."
_LOCALE_NOTE = "#20261108_kpopmodder: Name civic values and evidence while preserving all numeric conditions, effects and saved state."
_SCHOOL_NOTE = "#20261108_kpopmodder: Align descriptions with current recipient states and whole-region requirements; preserve rewards and lifecycle."
_CODE = {
    "common/decisions/HOK_KOR_civic_decisions.txt": (
        18, 11, "65958AB0D5CA22AAB617447E42AB29BB176ECEDEA4F54916E57FD2C5BAA93419",
        "5FD38E8F6B79BBEBCB5413E5C917854A4625C1AD7C3FBC038C1CA1A5209AA8CE"),
    "common/scripted_triggers/HOK_KOR_civic_triggers.txt": (
        1, 1, "9112E1395C0A0AF74B7663AA36CF1276D19CAAADD0319DB65C9FBC826FFDAA69",
        "DAFA368AA51AC8B674EE18A624888DF2B1C5981AA8BD662804C5B95D9A4D977E"),
    "events/HOK_KOR_civic_events.txt": (
        10, 6, "891DBD408AF6BEF80B4ABDB1A0325904A1992A15BE5E23452F51606A3B95D6BB",
        "C299AB32A34572B21570E233507DB1E2A3D8F8B660EE465C081CD12758A93A38"),
}
_VARIABLES = (
    "HOK_KOR_chaebol_influence", "HOK_KOR_civic_influence",
    "HOK_KOR_institutional_capture", "HOK_KOR_procurement_corruption",
)
_KEYS = _VARIABLES + ("HOK_KOR_prosecutor_defence_prepared",) + (
    "HOK_KOR_chaebol_influence_below_tt", "HOK_KOR_chaebol_influence_above_tt",
    "HOK_KOR_chaebol_influence_at_least_tt", "HOK_KOR_civic_influence_below_tt",
    "HOK_KOR_civic_influence_above_tt", "HOK_KOR_civic_influence_at_least_tt",
    "HOK_KOR_institutional_capture_below_tt", "HOK_KOR_civic_influence_change_tt",
    "HOK_KOR_institutional_capture_change_tt", "HOK_KOR_procurement_corruption_change_tt",
)
_ENGLISH = dict(zip(_KEYS[:5], (
    "Chaebol Influence", "Civil Society Influence", "Institutional Capture",
    "Procurement Corruption", "Evidence preservation completed",
)))
for _variable, _comparison in (
    (_VARIABLES[0], "below"), (_VARIABLES[0], "above"), (_VARIABLES[0], "at_least"),
    (_VARIABLES[1], "below"), (_VARIABLES[1], "above"), (_VARIABLES[1], "at_least"),
    (_VARIABLES[2], "below"),
):
    _words = _comparison.replace("_", " ")
    _ENGLISH[f"{_variable}_{_comparison}_tt"] = (
        f"${_variable}$ is {_words} §Y$RIGHT|0$§! (currently [?{_variable}|Y0])")
for _variable in _VARIABLES[1:]:
    _format = "+=0" if _variable == _VARIABLES[1] else "-=0"
    _ENGLISH[f"{_variable}_change_tt"] = f"${_variable}$: $RIGHT|{_format}$"
_STATE_LOCALES = tuple(
    f"localisation/{locale}/HOK_KOR_civic_state_l_{locale}.yml"
    for locale in ("english", "korean")
)
_SCHOOL_LOCALES = tuple(
    f"localisation/{locale}/HOK_KOR_democratic_expansion_l_{locale}.yml"
    for locale in ("english", "korean")
)
_SCHOOL_KEY = "HOK_KOR_technical_civic_schools_desc"
_SCHOOL_KOREAN_OLD = "기계의 눈금과 시민의 권리를 함께 가르치겠습니다.\\n경기·전라·충청의 소유·완전통제·부지가 필요합니다. 각 주에 슬롯·민간공장 2개씩, 전자공학 연구 25% 1회를 얻습니다."
_SCHOOL_ENGLISH_OLD = "We will teach people to read a machine's gauges and understand their rights as citizens.\\nRequires ownership, full control and construction space in Gyeonggi, Jeolla and Chungcheong. Each state receives two building slots and two civilian factories, alongside one 25% electronics research bonus."
_SCHOOL_ENGLISH_NEW = "We will teach people to read a machine's gauges and understand their rights as citizens.\\nRequires ownership and full control of Gyeonggi, both Jeolla states and both Chungcheong states. Gyeonggi, North Jeolla and South Chungcheong need building space; each gains two building slots and two civilian factories. Grants one 25% electronics research bonus."
_ROW = re.compile(r'^ ([A-Za-z0-9_.]+):0 "([^\r\n]*)"$', re.MULTILINE)
_METADATA = re.compile(r" tooltip = (HOK_KOR_[A-Za-z0-9_]+_tt)")
_SYNC = "hidden_effect = { HOK_KOR_sync_civic_state = yes }"
_RECOVERY_NOTE = "#20261109_kpopmodder: Hide recovery synchronisation expansion so the existing acknowledgement remains accessible."


