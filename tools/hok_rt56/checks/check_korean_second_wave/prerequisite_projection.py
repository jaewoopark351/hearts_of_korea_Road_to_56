#20261203_kpopmodder: Preserve check_korean_second_wave prerequisite projection in the legacy public namespace.
def focus_prerequisite_contract(block: Block) -> Block:
    """Reconstruct the reviewed edit in ordered AST form, independently of the text builder."""
    identifier = scalar(block, "id")
    if identifier not in PREREQUISITE_IDS:
        return block
    removed = ("KOR_hamgyeong_underground_resources" if identifier == PREREQUISITE_MINING
               else PREREQUISITE_REMOVALS[identifier])
    gate = one(block, "available")
    require(sum(entry == Entry("has_completed_focus", "=", removed) for entry in gate) == 1,
            f"prerequisite update baseline gate missing or duplicated: {identifier}")
    body = replace_entry(block, ("available",), tuple(
        entry for entry in gate if entry != Entry("has_completed_focus", "=", removed)))
    if identifier == PREREQUISITE_MINING:
        require(children(body, "prerequisite") == [parse("focus = KOR_develop_unsan_gold_mine")],
                "prerequisite update mining baseline changed")
        body = tuple(item for entry in body for item in (
            (entry, Entry("prerequisite", "=", parse("focus = KOR_hamgyeong_underground_resources")))
            if entry.key == "prerequisite" else (entry,)))
    return body

#20261010_kpopmodder: Keep the new royal gate, supply-anchor and courier-lifetime delta independent of prior source contracts.
ROYAL_IDEA_PATH = "common/ideas/HOK_KOR_royal_followup.txt"
ROYAL_AM_IDS = tuple("HOK_KOR_am_" + suffix for suffix in (
    "petition_calendar", "granary_ledgers", "relief_dispatches", "regimental_returns",
    "nco_examinations", "reserve_cadre", "mobilization_review", "technical_memorials",
    "civil_service_practicum", "merit_registers",
))
ROYAL_H2_IDS = tuple("HOK_KOR_hw_" + suffix for suffix in (
    "dispatch_codes", "courier_relays", "signal_logs", "relay_exercises",
))
ROYAL_REMOVALS = {
    identifier: ("KOR_reconstruction_confusian_order",) +
    (("KOR_reform_military",) if identifier == "HOK_KOR_am_regimental_returns" else
     ("KOR_revive_bibyeonsa",) if identifier == "HOK_KOR_am_technical_memorials" else ())
    for identifier in ROYAL_AM_IDS
}
ROYAL_REMOVALS.update({identifier: ("KOR_empire_of_hwan",) for identifier in ROYAL_H2_IDS})
ROYAL_SUPPLY_ROOT = "HOK_KOR_hw_provincial_inventory"
ROYAL_SUPPLY_OFFSETS = {
    ROYAL_SUPPLY_ROOT: (0, 0), "HOK_KOR_hw_provision_accounts": (-1, 1),
    "HOK_KOR_hw_inspection_circuits": (1, 1), "HOK_KOR_hw_supply_returns": (0, 2),
}
ROYAL_FOCUS_IDS = frozenset((*ROYAL_REMOVALS, ROYAL_SUPPLY_ROOT))
ROYAL_COURIER_IDEAS = tuple("HOK_KOR_hw_courier_service_" + str(tier) for tier in (1, 2))
ROYAL_OFFSET_ROOT = "KOR_urihwangsilsaranghoe"


