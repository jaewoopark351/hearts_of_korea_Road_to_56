#20261203_kpopmodder: Preserve check_korean_focus_update source equivalence in the legacy public namespace.
def source_equivalence(manifest: dict) -> None:
    """Allow only the manifest's exact icon substitutions and earlier port edits."""
    # [2026-09-22]_kpopmodder: Compare complete ordered blocks; never discard all icon/picture fields.
    for relative in (FOCUS_PATH, *IDEA_PATHS):
        #20260923_kpopmodder: Use the separately pinned policy revision only for its reviewed runtime paths.
        policy_source = relative in policy_update_lock()["runtime_text"]
        data = read_policy_source(relative) if policy_source else read_source_file(relative, updated=True)
        data = replace_tokens(data, {**PROVINCE_ID_MAP, **STATE_ID_MAP})
        expected = parse(apply_post_migration_fixes(relative, data).decode("utf-8-sig"))
        if relative == FOCUS_PATH:
            focuses = focus_blocks(expected)
            entries = {row["id"]: row for row in manifest["focuses"]}
            tree = one(expected, "focus_tree")
            updated = []
            for entry in tree:
                if entry.key != "focus" or not isinstance(entry.value, tuple):
                    updated.append(entry)
                    continue
                block = entry.value
                identifier = scalar(block, "id")
                if identifier in entries:
                    row = entries[identifier]
                    require(scalar(block, "icon") == row["previous_reference"], f"unreviewed prior focus icon: {identifier}")
                    block = replace_entry(block, ("icon",), row["new_reference"])
                if identifier == "KOR_independent_party_in_power":
                    reward = one(block, "completion_reward") + parse("""
                        if = {
                            limit = { OR = { has_idea = civilian_economy has_idea = low_economic_mobilisation } }
                            add_ideas = partial_economic_mobilisation
                        }
                    """)
                    block = replace_entry(block, ("completion_reward",), reward)
                updated.append(Entry(entry.key, entry.op, block))
            require(set(entries) <= set(focuses), "manifest refers to an unknown source focus")
            expected = replace_entry(expected, ("focus_tree",), tuple(updated))
        else:
            ideas = named(one(one(expected, "ideas"), "country"))
            for row in (item for item in manifest["ideas"] if item["source_file"] == relative):
                identifier = row["id"]
                expected_reference = row["new_reference"] if policy_source else row["previous_reference"]
                require(scalar(ideas[identifier], "picture") == expected_reference, f"unreviewed source idea picture: {identifier}")
                if not policy_source:
                    expected = replace_entry(expected, ("ideas", "country", identifier, "picture"), row["new_reference"])
        if relative == FOCUS_PATH:
            # [2026-09-23]_kpopmodder: Admit exact pinned layout changes without weakening any legacy gameplay field.
            from source_snapshot import read_second_wave_source
            latest = focus_blocks(parse(read_second_wave_source(FOCUS_PATH).decode("utf-8-sig")))
            current = focus_blocks(read_historical(ROOT / relative))
            for identifier, old in focus_blocks(expected).items():
                approved = LEGACY_LAYOUT_DELTA.get(identifier, set())
                actual = current[identifier]
                require(tuple(entry for entry in actual if entry.key not in approved)
                        == tuple(entry for entry in old if entry.key not in approved),
                        f"legacy focus changed beyond approved layout: {identifier}")
                for key in approved:
                    require(tuple(entry for entry in actual if entry.key == key)
                            == tuple(entry for entry in latest[identifier] if entry.key == key),
                            f"legacy layout differs from pinned donor: {identifier}/{key}")
        else:
            require(read(ROOT / relative) == expected, f"script differs beyond approved icon/map/MAN/economy edits: {relative}")


