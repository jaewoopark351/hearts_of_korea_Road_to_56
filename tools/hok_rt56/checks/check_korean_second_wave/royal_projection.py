#20261203_kpopmodder: Preserve check_korean_second_wave royal projection in the legacy public namespace.
def royal_focus_contract(block: Block, *, reverse: bool = False) -> Block:
    """Apply or reverse only the reviewed ordered-AST royal fields; retain all state scopes."""
    identifier = scalar(block, "id")
    if identifier in ROYAL_REMOVALS:
        removed = tuple(Entry("has_completed_focus", "=", value) for value in ROYAL_REMOVALS[identifier])
        gate = one(block, "available")
        if reverse:
            require(not any(entry in gate for entry in removed), f"royal removed gate unexpectedly retained: {identifier}")
            anchor = Entry("has_civil_war", "=", "no") if identifier in ROYAL_AM_IDS else Entry("is_subject", "=", "no")
            require(gate.count(anchor) == 1, f"royal retained availability anchor missing: {identifier}")
            gate = tuple(item for entry in gate for item in ((entry, *removed) if entry == anchor else (entry,)))
        else:
            require(all(gate.count(entry) == 1 for entry in removed), f"royal baseline completion gate changed: {identifier}")
            gate = tuple(entry for entry in gate if entry not in removed)
        block = replace_entry(block, ("available",), gate)
    if identifier == ROYAL_SUPPLY_ROOT:
        old_parent, new_parent = ("KOR_empire_of_hwan", "KOR_return_of_the_king") if reverse else ("KOR_return_of_the_king", "KOR_empire_of_hwan")
        old_x, new_x = ("6", "25") if reverse else ("25", "6")
        require(scalar(block, "relative_position_id") == old_parent and scalar(block, "x") == old_x
                and scalar(block, "y") == "1" and children(block, "prerequisite") == [parse(f"focus = {old_parent}")],
                "royal supply-root ancestor or layout fields changed")
        block = replace_entry(replace_entry(replace_entry(block, ("relative_position_id",), new_parent),
                                            ("x",), new_x), ("prerequisite",), parse(f"focus = {new_parent}"))
    return block


def royal_idea_contract(identifier: str, block: Block) -> Block:
    if identifier not in ROYAL_COURIER_IDEAS:
        return block
    require(one(block, "cancel") == parse("NOT = { has_completed_focus = KOR_empire_of_hwan }"),
            f"royal courier baseline lifetime changed: {identifier}")
    return replace_entry(block, ("cancel",), None)



