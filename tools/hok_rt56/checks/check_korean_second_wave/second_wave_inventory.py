#20261203_kpopmodder: Preserve check_korean_second_wave second wave inventory in the legacy public namespace.
def check_inventory(groups: dict[str, dict[str, Block]]) -> set[str]:
    legacy = focus_blocks(parse(read_source_file(FOCUS_PATH, updated=True).decode("utf-8-sig")))
    focuses = groups["focus"]
    added = focuses.keys() - legacy.keys()
    require(len(focuses) == 460 and len(added) == 134 and legacy.keys() <= focuses.keys(), "460-focus/134-addition identity contract")
    require(all(identifier.startswith(PREFIX) for identifier in added), "unprefixed second-wave focus")
    for kind, count in (("idea", 64), ("decision", 19), ("category", 5), ("dynamic", 12), ("sprite", 368)):
        require(len(groups[kind]) == count, f"expected {count} second-wave {kind} definitions")
    for identifier in added:
        block = focuses[identifier]
        require(scalar(block, "cost") == "5", f"second-wave 35-day duration changed: {identifier}")
        for key, value in (("cancel_if_invalid", "yes"), ("continue_if_invalid", "no"), ("available_if_capitulated", "no")):
            require(scalar(block, key) == value, f"second-wave focus cancellation changed: {identifier}/{key}")
    return set(added)


