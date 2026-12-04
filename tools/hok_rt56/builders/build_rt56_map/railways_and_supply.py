#20261203_kpopmodder: Preserve build_rt56_map railways and supply in the legacy public namespace.
def normalized_nonempty_lines(data: bytes) -> list[bytes]:
    return [line.rstrip() for line in split_lines(data) if line.strip()]


def build_railways() -> bytes:
    rt_data = (RT56_ROOT / "map/railways.txt").read_bytes()
    rt_lines = normalized_nonempty_lines(rt_data)
    old_routes = {
        b"2 4 11948 10110 4126 11977",
        b"4 4 11977 7204 7221 7125",
        b"2 5 7125 9981 848 10083 6928",
        b"4 5 7125 12040 11915 10065 4052",
    }
    found = old_routes & set(rt_lines)
    if found != old_routes:
        raise BuildError(f"RT56 Korean railway baseline changed; found {len(found)}/4 routes")
    kept = [line for line in rt_lines if line not in old_routes]

    donor_lines = normalized_nonempty_lines((HOK_ROOT / "map/railways.txt").read_bytes())
    vanilla_lines = normalized_nonempty_lines((VANILLA_ROOT / "map/railways.txt").read_bytes())
    remaining_vanilla = Counter(vanilla_lines)
    donor_additions: list[bytes] = []
    for line in donor_lines:
        if remaining_vanilla[line]:
            remaining_vanilla[line] -= 1
        else:
            donor_additions.append(line)
    remaining_donor = Counter(donor_lines)
    donor_removals: list[bytes] = []
    for line in vanilla_lines:
        if remaining_donor[line]:
            remaining_donor[line] -= 1
        else:
            donor_removals.append(line)
    if set(donor_removals) != old_routes or len(donor_removals) != 4:
        raise BuildError(f"unexpected HOK railway removals: {donor_removals!r}")
    # Four replacements plus thirty new local connections.
    if len(donor_additions) != 34:
        raise BuildError(f"expected 34 donor railway rows, found {len(donor_additions)}")
    rewritten = [replace_numeric_tokens(line, PROVINCE_ID_MAP) for line in donor_additions]
    duplicates = set(kept) & set(rewritten)
    if duplicates:
        raise BuildError(f"railway additions already exist in RT56: {sorted(duplicates)!r}")
    return join_rt_lines(kept + rewritten, final_newline=True)


def build_supply_nodes() -> bytes:
    rt_data = (RT56_ROOT / "map/supply_nodes.txt").read_bytes()
    rt_lines = normalized_nonempty_lines(rt_data)
    donor_lines = normalized_nonempty_lines((HOK_ROOT / "map/supply_nodes.txt").read_bytes())
    expected = [b"1 13418", b"1 13424", b"1 13436", b"1 11835", b"1 6963", b"1 6822"]
    if donor_lines[-6:] != expected:
        raise BuildError("HOK supply-node delta no longer matches the pinned six-row manifest")
    additions = [replace_numeric_tokens(line, PROVINCE_ID_MAP) for line in expected]
    merged = list(rt_lines)
    for line in additions:
        if line not in merged:
            merged.append(line)
    return join_rt_lines(merged, final_newline=True)


