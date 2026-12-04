#20261203_kpopmodder: Preserve check_korean_focus_update consent events in the legacy public namespace.
def check_consent_events(events: dict[str, Block], ideas: dict[str, Block]) -> None:
    # [2026-09-22]_kpopmodder: Keep acceptance, repeated eligibility checks, finite duration and refusal separate.
    eligibility = parse("NOT = { tag = KOR } FROM = { tag = KOR exists = yes is_faction_leader = yes has_government = democratic } is_in_faction_with = FROM NOT = { has_war_with = FROM }")
    cancellation = parse("OR = { NOT = { country_exists = KOR } NOT = { is_in_faction_with = KOR } has_war_with = KOR KOR = { is_faction_leader = no } KOR = { NOT = { has_government = democratic } } }")
    for number, idea, accepted, refused in ((1, "HOK_KOR_customs_participant_idea", 2, 3), (4, "HOK_KOR_license_participant_idea", 5, 6)):
        options = children(events[f"HOK_KOR_democratic_expansion.{number}"], "option")
        require(len(options) == 2, "treaty needs separate acceptance/refusal options")
        accept, decline = options
        expected = (parse('has_dlc = "Death or Dishonor"') if number == 4 else ()) + eligibility
        require(one(accept, "trigger") == expected, "treaty acceptance eligibility changed")
        effect = one(accept, "if")
        require(one(effect, "limit") == expected + parse(f"NOT = {{ has_idea = {idea} }}"), "treaty completion must recheck faction/peace/leader and existing agreement")
        require(one(effect, "add_timed_idea") == parse(f"idea = {idea} days = 730"), "treaty duration/grant changed")
        require(one(one(effect, "FROM"), "country_event") == parse(f"id = HOK_KOR_democratic_expansion.{accepted} hours = 6"), "acceptance notice receiver changed")
        reject_effect = one(decline, "if")
        require(one(reject_effect, "limit") == parse("FROM = { exists = yes }"), "refusal must guard a surviving inviter")
        require(one(one(reject_effect, "FROM"), "country_event") == parse(f"id = HOK_KOR_democratic_expansion.{refused} hours = 6"), "refusal notice receiver changed")
        require(not any(entry.key in ("add_ideas", "add_timed_idea", "add_relation_modifier") for entry in walk(decline)), "declining a treaty grants its benefits")
        require(one(ideas[idea], "cancel") == cancellation, "treaty cancellation on relationship/government loss changed")


