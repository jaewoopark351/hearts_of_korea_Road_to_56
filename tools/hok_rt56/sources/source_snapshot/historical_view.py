#20261203_kpopmodder: Preserve source_snapshot historical view in the legacy public namespace.
def _historical_runtime(relative: str | Path, data: bytes) -> bytes:
    from korean_state_split import historical_bytes
    return historical_bytes(Path(relative).as_posix(), data)

# [2026-09-22]_kpopmodder: Keep uncommitted artwork provenance separate from the immutable gameplay base.
ICON_LOCK_PATH = Path(__file__).with_name("hok_icon_lock.json")
ICON_ROOT = SOURCE_CACHE_ROOT / "hok-icons-20260922"
ICON_MANIFEST = "docs/data/HOK_KOREAN_FOCUS_ICON_MANIFEST.json"

#20260923_kpopmodder: Isolate the reviewed second-wave delta from the historical world and artwork inputs.
SECOND_WAVE_COMMIT = "be5fb40dbd8de33e5adbf65e808bcb0e8c283560"
SECOND_WAVE_LOCK_PATH = Path(__file__).with_name("hok_second_wave_lock.json")
SECOND_WAVE_ROOT = SOURCE_CACHE_ROOT / "hok-second-wave-be5fb40"
SECOND_WAVE_FOCUS_PATH = "common/national_focus/korea.txt"
SECOND_WAVE_DOCUMENTATION_ROOT = REPO_ROOT / "docs/upstream/hok-second-wave-be5fb40"

#20260923_kpopmodder: Reconstruct the reviewed 17-file policy delta without trusting the donor's later working tree.
POLICY_UPDATE_LOCK_PATH = Path(__file__).with_name("hok_policy_update_lock.json")
POLICY_UPDATE_DOCUMENTATION_ROOT = REPO_ROOT / "docs/upstream/hok-policy-update-20260923"


#20260926_kpopmodder: Pin only the reviewed localisation commit, preserving every historical gameplay/artwork input.
LOCALISATION_UPDATE_COMMIT = "8609d0b61e4c00e6be6c204dcf31cfa41150664e"
LOCALISATION_UPDATE_LOCK_PATH = Path(__file__).with_name("hok_localisation_update_lock.json")


#20261003_kpopmodder: Preserve the approved uncommitted material-cycle module as an exact local source snapshot.
MATERIAL_CYCLE_LOCK_PATH = Path(__file__).with_name("hok_material_cycle_lock.json")
MATERIAL_CYCLE_SNAPSHOT_ROOT = "docs/upstream/hok-material-cycle-20261003"
MATERIAL_CYCLE_TEXT_PATHS = (
    "common/ideas/HOK_KOR_common_followup.txt",
    "common/decisions/HOK_KOR_common_followup.txt",
    "common/decisions/categories/HOK_KOR_common_followup.txt",
    "interface/HOK_KOR_material_cycle_icons.gfx",
    "localisation/english/HOK_KOR_common_followup_l_english.yml",
    "localisation/korean/HOK_KOR_common_followup_l_korean.yml",
)
MATERIAL_CYCLE_ASSET_PATHS = (
    "gfx/interface/decisions/HOK_KOR/material_cycle/cmn_emergency_material_cycle.dds",
    "gfx/interface/decisions/HOK_KOR/material_cycle/cmn_material_cycle_projects.dds",
    "gfx/interface/ideas/HOK_KOR/material_cycle/cmn_emergency_material_cycle_boost.dds",
)
MATERIAL_CYCLE_DOCUMENTATION_PATHS = (
    "docs/HOK_KOREAN_REGIONAL_COMMON_FOLLOWUP_SPEC.md",
    "docs/HOK_KOREAN_MATERIAL_CYCLE_REWARD_SPEC.md",
    "docs/HOK_KOREAN_MATERIAL_CYCLE_ICON_CREDITS.md",
    "docs/data/HOK_KOREAN_MATERIAL_CYCLE_ICON_MANIFEST.json",
    "docs/incidents/2026-10-02-korean-material-cycle.md",
    "docs/assets/korean-material-cycle-icons/sources/CREDITS.txt",
    "docs/assets/korean-material-cycle-icons/sources/Circle.png",
    "docs/assets/korean-material-cycle-icons/sources/Circular Arrows.png",
    "docs/assets/korean-material-cycle-icons/sources/Factories2.png",
    "docs/assets/korean-material-cycle-icons/sources/Steel.png",
    "docs/assets/korean-material-cycle-icons/sources/clock-original.png",
)
MATERIAL_CYCLE_RUNTIME_PATHS = MATERIAL_CYCLE_TEXT_PATHS + MATERIAL_CYCLE_ASSET_PATHS

#20261003_kpopmodder: Freeze only the author's reviewed decision/spirit prose after the existing material-cycle layer.
PROSE_UPDATE_BASE_COMMIT = "43dbb38ac2553942e898e6093a2a46f0430995fc"
PROSE_UPDATE_LOCK_PATH = Path(__file__).with_name("hok_prose_update_lock.json")
PROSE_UPDATE_SNAPSHOT_ROOT = "docs/upstream/hok-prose-update-20261003"
PROSE_UPDATE_DOCUMENTATION_PATHS = (
    "docs/HOK_KOREAN_DECISION_SPIRIT_PROSE_PLAN.md",
    "docs/incidents/2026-10-03-korean-decision-spirit-prose.md",
)


#20261005_kpopmodder: Pin only the committed two-line decision notice, keeping every historical source lock intact.
FOCUS_TOOLTIP_COMMIT = "062a60287e00ac11352c38bca0fca1ae556e7801"
FOCUS_TOOLTIP_LOCK_PATH = Path(__file__).with_name("hok_focus_tooltip_update_lock.json")


