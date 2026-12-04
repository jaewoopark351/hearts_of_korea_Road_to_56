#20261203_kpopmodder: Preserve check_korean_second_wave prerequisite contract in the legacy public namespace.
def check_focus_prerequisite_update(groups: dict[str, dict[str, Block]]) -> None:
    lock = prerequisite_update_lock()
    require((lock["path"], lock["source_commit"], lock["base_commit"]) == (
        FOCUS_PATH, "af6fccf2248311c01565c796555ed334ec685015", "062a60287e00ac11352c38bca0fca1ae556e7801"),
        "unreviewed focus-prerequisite source revision or target")
    identifiers = [edit["focus_id"] for edit in lock["edits"]]
    require(len(identifiers) == 6 and set(identifiers) == PREREQUISITE_IDS,
            "focus-prerequisite update must contain exactly the six reviewed focuses")
    base = parse(subprocess.check_output(git_command() + ["cat-file", "blob", lock["base_blob"]]).decode("utf-8-sig"))
    source = parse(subprocess.check_output(git_command() + ["cat-file", "blob", lock["blob"]]).decode("utf-8-sig"))
    tree = tuple(Entry(entry.key, entry.op, focus_prerequisite_contract(entry.value))
                 if entry.key == "focus" and isinstance(entry.value, tuple) else entry
                 for entry in one(base, "focus_tree"))
    require(source == replace_entry(base, ("focus_tree",), tree),
            "donor prerequisite update changed an unrelated field, definition or declaration order")

    #20261010_kpopmodder: Audit the earlier six-focus delta underneath the strictly reversed royal AST layer.
    focuses = {identifier: royal_focus_contract(block, reverse=True) for identifier, block in groups["focus"].items()}
    previous = focus_blocks(expected_script(FOCUS_PATH, prerequisite_update=False, royal_update=False))
    require(list(focuses) == list(previous), "prerequisite update changed focus IDs or declaration order")
    changed = {identifier for identifier in focuses if focuses[identifier] != previous[identifier]}
    require(changed == PREREQUISITE_IDS, f"prerequisite update changed the wrong focuses: {sorted(changed)}")
    for identifier, block in focuses.items():
        require(block == focus_prerequisite_contract(previous[identifier]),
                f"prerequisite update changed unrelated ordered focus fields: {identifier}")
        if identifier not in PREREQUISITE_IDS:
            continue
        unchanged = lambda body: tuple(entry for entry in body if entry.key not in ("prerequisite", "available"))
        require(unchanged(block) == unchanged(previous[identifier]),
                f"prerequisite update changed rewards, timing, layout, AI or lifecycle: {identifier}")
        required = [parse(f"focus = {parent}") for parent in PREREQUISITE_PARENTS[identifier]]
        require(children(block, "prerequisite") == required,
                f"prerequisite update changed parent order or AND grouping: {identifier}")
        require(one(block, "available") == parse(PREREQUISITE_AVAILABLE[identifier]),
                f"prerequisite update removed a retained gate or kept the obsolete entry gate: {identifier}")
        require(all(parent in focuses for parent in PREREQUISITE_PARENTS[identifier]),
                f"prerequisite update references a missing focus: {identifier}")
    # Later occupation and logistics rewards retain their original world/military-first conditions.
    for gate, later in PREREQUISITE_LATER_GATES.items():
        for identifier in later:
            require(one(focuses[identifier], "available") == one(previous[identifier], "available")
                    and Entry("has_completed_focus", "=", gate) in one(focuses[identifier], "available"),
                    f"prerequisite update removed a later policy completion gate: {identifier}/{gate}")

#20261010_kpopmodder: Model relative coordinates and the one inherited royal HIDE offset separately from engine rendering.
