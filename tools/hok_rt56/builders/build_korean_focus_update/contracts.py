#20261203_kpopmodder: Preserve build_korean_focus_update contracts in the legacy public namespace.
#!/usr/bin/env python3
"""Build only the pinned September 2026 HOK Korean focus update.

Keep the historical inputs intact and layer only the pinned be5fb40 Korean
second wave over their generated outputs. This builder never writes to the
donor or prepares its own inputs.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

from build_rt56_map import HOK_ROOT, PROVINCE_ID_MAP, REPO_ROOT, STATE_ID_MAP
from migrate_hok_ids import apply_post_migration_fixes, replace_tokens
from source_snapshot import (
    ICON_MANIFEST, icon_lock, read_icon_source, SECOND_WAVE_RUNTIME_PATHS,
    SECOND_WAVE_FOCUS_PATH, read_second_wave_source, second_wave_lock,
    policy_update_lock, read_policy_source, localisation_update_lock, read_localisation_source,
    MATERIAL_CYCLE_RUNTIME_PATHS, material_cycle_lock, read_material_cycle_source,
    PROSE_UPDATE_RUNTIME_PATHS, prose_update_lock, read_prose_source, verify_prose_snapshot,
    focus_tooltip_update_lock, apply_focus_tooltip_update,
    prerequisite_update_lock, apply_focus_prerequisite_update,
    royal_update_lock, apply_royal_update,
    CIVIC_UPDATE_RUNTIME_PATHS, civic_update_lock, read_civic_source, apply_civic_update,
    english_translation_lock, english_comment_translation_lock, apply_english_translation,
    shipbuilding_update_lock, verify_shipbuilding_snapshot, apply_shipbuilding_update, shipbuilding_addition,
    feature_update_lock, verify_feature_snapshot, apply_feature_update, feature_addition,
    democratic_layout_lock, verify_democratic_layout_snapshot, apply_democratic_layout_update,
    apply_prospecting_focus, prospecting_additions, prospecting_lock, verify_prospecting_snapshot,
)
from korean_second_wave_geography import apply_second_wave_geography, verify_geography_inputs, LOCALISATION_PATHS
#20261107_kpopmodder: Add only the two HOK-specific state-name outputs to the established focus-builder allowlist.
from korean_state_split_content import locale_paths as state_split_locale_paths
#20261108_kpopmodder: Keep new CNDP files under the existing Korean generator's explicit ownership.
from upstream_content_update import addition_paths as content_addition_paths
#20261111_kpopmodder: Keep the sixteen new bilateral-defense paths in the explicit Korean generator allowlist.
from upstream_us_defense import lock as defense_lock


# [2026-09-22]_kpopmodder: Pin the approved Korean update separately from the historical donor base.
FOCUS_COMMIT = "da815305e3ce00186a487b3a378bf8536ff59146"
AI_COMMIT = "118d7b53dfdbc120fcfe4b9d6792e66b2b519be7"
SOURCE_HASHES = {
    Path("common/decisions/HOK_KOR_democratic_expansion.txt"):
        "C798B0EB016CB22DA409C66E54FFDB65FE1860DA78C2B41C5889D334AC2AAD2B",
    Path("common/decisions/HOK_KOR_industry_expansion.txt"):
        "2872F4781FF6828E74902CAA10B107DF1B15EE3877717CEEAEED66B58D98E1C0",
    Path("common/decisions/categories/HOK_KOR_democratic_expansion.txt"):
        "0BD424CFADD58693EB6083F7CEF1E7F916E64EEFFD792CF762AAEF40FEB7C06E",
    Path("common/decisions/categories/HOK_KOR_industry_expansion.txt"):
        "140234E91FC12703F5263A80583EF5452B3D1B96E0B8C09931D4037B6225894D",
    Path("common/ideas/HOK_KOR_democratic_expansion.txt"):
        "B9AFBF64FFC29C83DDECE0B251A8C862190CDCD85E24435E42C65BB8ACDE3AFC",
    Path("common/ideas/HOK_KOR_industry_expansion.txt"):
        "067B1CB40D071A2962090C621F63A7E8DA12B9AB66043CF7AB0B79E7928E1828",
    Path("common/ideas/HOK_KOR_military_expansion.txt"):
        "FB2C18AC3BE0DEAAD30714B8F4624324B646F294D9094D35871DAC0E441D7578",
    Path("common/ideas/korea.txt"):
        "DE22B2B0F7733AE5BC5A1564D9BBA8F47AE439456F893E6238903AC8BE953254",
    Path("common/modifiers/HOK_KOR_democratic_expansion.txt"):
        "E91E6E987B2AE60597C805180B657112E3ADF2A4DB1C41BAF09275681B40A64B",
    Path("common/national_focus/korea.txt"):
        "49EC715410B6931E51A6ABB297F7BE17E85D75A1AF72F4A70155E7824A54F903",
    Path("events/HOK_KOR_democratic_expansion.txt"):
        "62264F2E2AAEC8A2826427BB3C5D64D04194DA840616C1E4A0DD6CBD489999DF",
    Path("localisation/english/HOK_KOR_democratic_expansion_l_english.yml"):
        "472FD3CF3D03C2F3A4B50146EB0BA751EB372E049D29715573B1F7E065C6E442",
    Path("localisation/english/HOK_KOR_expansion_navigation_l_english.yml"):
        "EBAEB4761AB88B5549F8892EA32B5A991C00B7F11E6306ED517174113E5A43B7",
    Path("localisation/english/HOK_KOR_industry_expansion_l_english.yml"):
        "0D88A0FB1B87A16AE4F16463929D7FA2A049E1237A18D02B716CE644FC94CB0B",
    Path("localisation/english/HOK_KOR_military_expansion_l_english.yml"):
        "F685247B25DD78F4A001B7277E22807D2A2719032D58E73EFEFE671BD49B2725",
    Path("localisation/korean/HOK_KOR_democratic_expansion_l_korean.yml"):
        "E409D69E52AA702A6A80CFE31BD23C354AA062B609492441FBD2B6F211F089F5",
    Path("localisation/korean/HOK_KOR_expansion_navigation_l_korean.yml"):
        "3385ECE1AA8169FFA6B44CAEDFAAD70E6DE5DDAEF3804847EED920404CD353BE",
    Path("localisation/korean/HOK_KOR_industry_expansion_l_korean.yml"):
        "9FABB9B080EAD1E6C7C35B6459A488360C9192EBBDFDF1135C9D9C03D1123F9E",
    Path("localisation/korean/HOK_KOR_military_expansion_l_korean.yml"):
        "73C8678935B6D09DBE6C82A306B790CB4CDB31656AD43BF243F26D33C66AA4E2",
    Path("common/ai_strategy_plans/KOR_historical_strategy_plan.txt"):
        "18C56A24FF5C93A944E58D71BB81AFFADC332601861D980EF243ACF028D2A3E8",
}
GAMEPLAY_PATHS = tuple(SOURCE_HASHES)
ICON_ASSET_PATHS = tuple(Path(relative) for relative in icon_lock()["runtime_assets"])
# [2026-09-23]_kpopmodder: Extend the reviewed allowlist without repinning unrelated historical generators.
#20261003_kpopmodder: Add only the reviewed material-cycle module to the existing generated allowlist.
OUTPUT_PATHS = tuple(dict.fromkeys(GAMEPLAY_PATHS + ICON_ASSET_PATHS + tuple(Path(p) for p in SECOND_WAVE_RUNTIME_PATHS)
                                 + tuple(Path(p) for p in MATERIAL_CYCLE_RUNTIME_PATHS)
                                 + tuple(Path(p) for p in CIVIC_UPDATE_RUNTIME_PATHS)
                                 + tuple(Path(p) for p in english_translation_lock()["runtime_text"])
                                 + tuple(Path(p) for group in ("runtime_text", "runtime_assets") for p in shipbuilding_update_lock()[group])
                                 + tuple(Path(p) for group in ("runtime_text", "runtime_assets") for p in feature_update_lock()[group])
                                 + tuple(Path(p) for p in prospecting_lock()["additions"])
                                 + tuple(Path(p) for p in state_split_locale_paths())
                                 + tuple(Path(p) for p in content_addition_paths('focus'))
                                 + tuple(Path(p) for p,record in defense_lock()['outputs'].items() if record['previous_sha256'] is None)))
SOURCE_COMMITS = {
    relative: AI_COMMIT if relative.parts[1] == "ai_strategy_plans" else FOCUS_COMMIT
    for relative in GAMEPLAY_PATHS
}

# [2026-09-22]_kpopmodder: Refuse to overwrite any work beyond the three reviewed pre-update outputs.
ACCEPTED_PRIOR_OUTPUT_HASHES = {
    # [2026-09-22]_kpopmodder: Accept the reviewed generated tree before the independent-party reward update.
    Path("common/national_focus/korea.txt"):
        "1E14EBB08B466214967FEA0463A23D981716CE376A8A562172C979D299182F30",
    Path("common/ideas/korea.txt"):
        "BB53994155D4800B86AD260E32572D54A4FD8D21DEDBE97A8F05B6B8B40F0927",
    Path("common/ai_strategy_plans/KOR_historical_strategy_plan.txt"):
        "09AED7585E784FC4C87FA938862AF7DC053D7A2064C244F77AC2006E6561AC6D",
}
# [2026-09-22]_kpopmodder: Accept only the reviewed pre-artwork outputs, including the user's existing reward change.
ACCEPTED_PRIOR_OUTPUT_HASHES.update({
    Path(relative): digest for relative, digest in icon_lock()["prior_output_sha256"].items()
})
ACCEPTED_PRIOR_OUTPUT_HASHES.update({
    Path(relative): digest for relative, digest in second_wave_lock()["accepted_previous_outputs"].items()
})
# [2026-09-23]_kpopmodder: Permit only byte-identical imported regional text before adding the reviewed RT56 descriptions.
ACCEPTED_PRIOR_OUTPUT_HASHES.update({
    Path(relative): second_wave_lock()["runtime_text"][relative]["sha256"] for relative in LOCALISATION_PATHS
})
#20260923_kpopmodder: Accept only the ten reviewed pre-policy outputs, preserving unrelated user changes.
ACCEPTED_PRIOR_OUTPUT_HASHES.update({
    Path(relative): record["previous_output_sha256"]
    for relative, record in policy_update_lock()["runtime_text"].items()
})
#20260926_kpopmodder: Accept only the reviewed pre-localisation outputs for this text-only sync.
ACCEPTED_PRIOR_OUTPUT_HASHES.update({
    Path(relative): record["previous_output_sha256"]
    for relative, record in localisation_update_lock()["runtime_text"].items()
})
#20261003_kpopmodder: Accept the exact pre-update outputs and separately proved Windows checkout variants.
ACCEPTED_PRIOR_OUTPUT_HASHES.update({
    Path(relative): record["previous_output_sha256"]
    for relative, record in material_cycle_lock()["runtime_text"].items()
    if "previous_output_sha256" in record
})
#20261003_kpopmodder: Accept only the reviewed immediate prior output for each prose file.
ACCEPTED_PRIOR_OUTPUT_HASHES.update({
    Path(relative): record["previous_output_sha256"]
    for relative, record in prose_update_lock()["runtime_text"].items()
})
#20261005_kpopmodder: Accept only the reviewed complete pre-tooltip tree for the final source overlay.
ACCEPTED_PRIOR_OUTPUT_HASHES[Path(SECOND_WAVE_FOCUS_PATH)] = focus_tooltip_update_lock()["previous_output_sha256"]
#20261010_kpopmodder: Accept only the byte-exact tooltip ancestor for the six prerequisite edits.
ACCEPTED_PRIOR_OUTPUT_HASHES[Path(SECOND_WAVE_FOCUS_PATH)] = prerequisite_update_lock()["previous_output_sha256"]
#20261010_kpopmodder: Accept only the two reviewed royal ancestors, preserving any independent user edits.
ACCEPTED_PRIOR_OUTPUT_HASHES.update({
    Path(relative): record["previous_output_sha256"]
    for relative, record in royal_update_lock()["runtime_text"].items()
})

#20261012_kpopmodder: Accept only the exact reviewed ancestors of the two civic integration edits.
ACCEPTED_PRIOR_OUTPUT_HASHES.update({
    Path(relative): record["previous_output_sha256"]
    for relative, record in civic_update_lock()["runtime_text"].items()
    if "previous_output_sha256" in record
})
#20261020_kpopmodder: Accept only the exact existing English-channel files before their reviewed translation.
ACCEPTED_PRIOR_OUTPUT_HASHES.update({
    Path(relative): record["previous_output_sha256"]
    for relative, record in english_translation_lock()["runtime_text"].items()
})
#20261020_kpopmodder: Apply the shipbuilding module only over the exact reviewed compatibility ancestors.
ACCEPTED_PRIOR_OUTPUT_HASHES.update({
    Path(relative): record["previous_output_sha256"]
    for relative, record in shipbuilding_update_lock()["runtime_text"].items()
    if "previous_output_sha256" in record
})
#20261031_kpopmodder: Accept the exact reviewed ancestors before integrating the new Korean DLC systems.
ACCEPTED_PRIOR_OUTPUT_HASHES.update({
    Path(relative): record["previous_output_sha256"]
    for relative, record in feature_update_lock()["runtime_text"].items()
    if "previous_output_sha256" in record
})
#20261101_kpopmodder: Accept only the reviewed feature output before applying the democratic placement overlay.
ACCEPTED_PRIOR_OUTPUT_HASHES[Path(SECOND_WAVE_FOCUS_PATH)] = democratic_layout_lock()["runtime_text"][SECOND_WAVE_FOCUS_PATH]["previous_output_sha256"]
CHECKOUT_RESTORATION_HASHES = {
    Path(relative): record["previous_output_sha256"]
    for relative, record in material_cycle_lock()["checkout_restoration"].items()
    if relative not in PROSE_UPDATE_RUNTIME_PATHS
}
PORT_NOTES = {
    Path("common/national_focus/korea.txt"):
        "# [2026-09-22]_kpopmodder: Preserve the approved RT56 map IDs and fifteen-state Manchurian integration in the updated HOK tree.",
    Path("common/decisions/HOK_KOR_industry_expansion.txt"):
        "# [2026-09-22]_kpopmodder: Use the approved RT56 Korean state IDs for project conditions, rewards, cancellation and highlighting.",
}


