#20261203_kpopmodder: Preserve check_korean_second_wave historical shipbuilding in the legacy public namespace.
def remove_shipbuilding_update(relative: str, data: bytes) -> bytes:
    return _remove_shipbuilding_update(relative, remove_feature_update(relative, data))

# [2026-09-23]_kpopmodder: Compare immutable donor input with only reviewed port transformations, never builder output.
DONOR_OVERLAY = "gfx/interface/goals/HOK_KOR/shine_overlay.dds"
OVERLAY_HASH = "BB416649358C73D34AACD46BAD61BC44211FAC8111627B56E25F385AD98F4448"


#20261003_kpopmodder: Audit the frozen material-cycle delta without relaxing earlier focus, geography or source contracts.
MATERIAL_IDEA_PATH = "common/ideas/HOK_KOR_common_followup.txt"
MATERIAL_DECISION_PATH = "common/decisions/HOK_KOR_common_followup.txt"
MATERIAL_CATEGORY_PATH = "common/decisions/categories/HOK_KOR_common_followup.txt"
MATERIAL_GFX_PATH = "interface/HOK_KOR_material_cycle_icons.gfx"
MATERIAL_LOCALES = tuple(f"localisation/{language}/HOK_KOR_common_followup_l_{language}.yml"
                        for language in ("english", "korean"))
MATERIAL_TIERS = ("HOK_KOR_cmn_material_cycle_1", "HOK_KOR_cmn_material_cycle_2")
MATERIAL_BOOST = "HOK_KOR_cmn_emergency_material_cycle_boost"
MATERIAL_DECISION = "HOK_KOR_cmn_emergency_material_cycle"
MATERIAL_CATEGORY = "HOK_KOR_cmn_material_cycle_projects"
MATERIAL_FOCUS = "HOK_KOR_cmn_closed_material_cycle"
MATERIAL_SPRITES = {
    "GFX_idea_HOK_KOR_icon_cmn_emergency_material_cycle_boost":
        "gfx/interface/ideas/HOK_KOR/material_cycle/cmn_emergency_material_cycle_boost.dds",
    "GFX_HOK_KOR_decision_cmn_emergency_material_cycle":
        "gfx/interface/decisions/HOK_KOR/material_cycle/cmn_emergency_material_cycle.dds",
    "GFX_HOK_KOR_decision_category_cmn_material_cycle_projects":
        "gfx/interface/decisions/HOK_KOR/material_cycle/cmn_material_cycle_projects.dds",
}


#20261003_kpopmodder: Keep the prose import bounded to the fourteen reviewed module pairs and six protected descriptions.
PROSE_CHANGED_COUNTS = {
    "industry_expansion": 16, "military_expansion": 10, "democratic_expansion": 14,
    "communist_policy": 13, "communist_governance": 9, "communist_development": 8,
    "fascist_procurement": 5, "fascist_staff": 2, "fascist_mobilization": 3,
    "fascist_followup": 8, "constitutional_followup": 7, "royal_followup": 15,
    "common_followup": 9, "manchurian_followup": 5,
}
PROSE_PATHS = frozenset(
    f"localisation/{language}/HOK_KOR_{module}_l_{language}.yml"
    for language in ("english", "korean") for module in PROSE_CHANGED_COUNTS
)
PROSE_PROTECTED = frozenset(identifier + "_desc" for identifier in (
    *MATERIAL_TIERS, MATERIAL_BOOST, MATERIAL_DECISION,
    "HOK_KOR_rapid_repairs_spirit", "HOK_KOR_air_maintenance_spirit",
))
PROSE_NOTE = "#20261003_kpopmodder: Explain new decision and spirit policies through concrete circumstances; preserve gameplay and lifecycle rules."
PROSE_TONE_NOTE = "#20261003_kpopmodder: Apply varied HOI4 fascist and communist voices to description narrative; preserve effects and explicit rules."
PROSE_COAST_NOTE = "#20261003_kpopmodder: Clarify Gyeongsang coastal-state wording without changing construction requirements."
PROSE_TONE_MODULES = frozenset((
    "communist_policy", "communist_governance", "communist_development",
    "fascist_procurement", "fascist_staff", "fascist_mobilization", "fascist_followup",
))
PROSE_ROW = re.compile(rb'([ \t]+(?P<key>[A-Za-z0-9_.-]+):(?P<version>\d+) ")(?P<value>(?:[^"\\\r\n]|\\.)*)("[ \t]*)')

#20261010_kpopmodder: Audit only the six frozen prerequisite edits; retain later policy gates and every unrelated focus field.
PREREQUISITE_MINING = "HOK_KOR_cmn_ore_classification"
PREREQUISITE_REMOVALS = {
    "HOK_KOR_cmn_export_invoices": "KOR_support_light_industry_export",
    "HOK_KOR_cm_court_clerks": "KOR_reaffirming_the_independence_of_the_judiciary",
    "HOK_KOR_cm_public_patronage": "KOR_modern_sejong_the_great",
    "HOK_KOR_nrsc_military_administration": "KOR_korea_reigns_above_the_world",
    "HOK_KOR_nrsc_interservice_liaison": "KOR_prussia_in_the_far_east",
}
PREREQUISITE_IDS = frozenset((PREREQUISITE_MINING, *PREREQUISITE_REMOVALS))
PREREQUISITE_PARENTS = {
    PREREQUISITE_MINING: ("KOR_develop_unsan_gold_mine", "KOR_hamgyeong_underground_resources"),
    "HOK_KOR_cmn_export_invoices": ("KOR_devalue_the_won",),
    "HOK_KOR_cm_court_clerks": ("KOR_nomination_prime_minister",),
    "HOK_KOR_cm_public_patronage": ("KOR_nomination_prime_minister",),
    "HOK_KOR_nrsc_military_administration": ("HOK_KOR_nrsc_staff_regulations",),
    "HOK_KOR_nrsc_interservice_liaison": ("KOR_empowering_the_nrsc",),
}
PREREQUISITE_AVAILABLE = {
    PREREQUISITE_MINING: "has_civil_war = no",
    "HOK_KOR_cmn_export_invoices": "has_civil_war = no",
    "HOK_KOR_cm_court_clerks": "has_government = democratic has_civil_war = no has_completed_focus = KOR_nomination_prime_minister",
    "HOK_KOR_cm_public_patronage": "has_government = democratic has_civil_war = no has_completed_focus = KOR_nomination_prime_minister",
    "HOK_KOR_nrsc_military_administration": "has_government = fascism has_civil_war = no has_completed_focus = KOR_establishment_of_the_national_salvation_army any_controlled_state = { NOT = { is_core_of = ROOT } is_fully_controlled_by = ROOT }",
    "HOK_KOR_nrsc_interservice_liaison": "has_government = fascism has_civil_war = no has_completed_focus = KOR_establishment_of_the_national_salvation_army",
}
PREREQUISITE_LATER_GATES = {
    "KOR_korea_reigns_above_the_world": (
        "HOK_KOR_nrsc_civil_supply_offices", "HOK_KOR_nrsc_claims_accounts", "HOK_KOR_nrsc_civil_administration_rules",
    ),
    "KOR_prussia_in_the_far_east": (
        "HOK_KOR_nrsc_joint_logistics_board", "HOK_KOR_nrsc_joint_dispatch_records", "HOK_KOR_nrsc_service_supply_rules",
    ),
}


