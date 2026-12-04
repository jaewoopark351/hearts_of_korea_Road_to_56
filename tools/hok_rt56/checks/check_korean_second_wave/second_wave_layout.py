#20261203_kpopmodder: Preserve check_korean_second_wave second wave layout in the legacy public namespace.
def check_layout(focuses: dict[str, Block], added: set[str]) -> None:
    # [2026-09-23]_kpopmodder: Declaration order is checked separately from existence and gameplay prerequisites.
    declared: set[str] = set()
    for identifier, block in focuses.items():
        anchors = [entry.value for entry in block if entry.key == "relative_position_id"]
        require(len(anchors) <= 1, f"multiple relative anchors: {identifier}")
        require(not anchors or anchors[0] in declared, f"relative anchor is missing, forward or cyclic: {identifier}")
        declared.add(identifier)
        for key in ("prerequisite", "mutually_exclusive"):
            for relation in children(block, key):
                require(all(entry.key == "focus" and entry.value in focuses for entry in relation), f"unknown {key}: {identifier}")
                if key == "mutually_exclusive" and identifier in added:
                    for entry in relation:
                        inverse = {item.value for peer in children(focuses[entry.value], key) for item in peer}
                        require(identifier in inverse, f"asymmetric new mutual exclusion: {identifier}/{entry.value}")
    require(sum(not any(entry.key == "relative_position_id" for entry in block) for block in focuses.values()) == 7,
            "second-wave absolute layout anchor count changed")


