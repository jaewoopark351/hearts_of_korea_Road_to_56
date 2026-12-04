#20261203_kpopmodder: Preserve korean_state_split_shared regional groups in the legacy public namespace.
def _groups(mapping: Mapping[int, int]):
    missing = sorted({child for _, child in REGIONS} - mapping.keys())
    if missing:
        raise SplitSharedError(f"missing new state mappings: {missing}")
    pairs = {EXISTING[old]: mapping[child] for old, child in REGIONS}
    if len(set(pairs.values())) != 6 or set(pairs) & set(pairs.values()):
        raise SplitSharedError("successor IDs must be distinct from retained state IDs")
    north = (527, pairs[527], 918, pairs[918], 917, pairs[917])
    south = (525, 1144, 1145, pairs[1145], 920, pairs[920], 919, pairs[919], 1146)
    return pairs, north, south


def _sea_groups(text: str, north: tuple[int, ...], south: tuple[int, ...], newline: str) -> str:
    nodes = parse(text)
    filters = [n for n in walk(nodes) if n.block and n.key == "states_filter"
               and any(a.key == "start_civil_war" for a in _ancestors(n))
               and any(c.key == "is_controlled_by" and c.value == "ROOT" for c in n.children)]
    target = []
    for node in filters:
        ors = [c for c in node.children if c.block and c.key == "OR"]
        if len(ors) != 1:
            continue
        group = ors[0]
        ids = {int(c.value) for c in group.children if c.key == "state" and c.value.isdigit()}
        if ids == {918, 527, 525}:
            target.append((group, north + (525,)))
        elif ids == {919, 920, 917, 1144, 1145, 1146}:
            target.append((group, tuple(i for i in south if i != 525)))
    if len(target) != 2:
        raise SplitSharedError(f"SEA civil-war filters expected two reviewed sets, found {len(target)}")
    return _splice(text, [(n.start, n.end, _membership_block(text, n, ids, newline)) for n, ids in target])


def _trigger_groups(text: str, north: tuple[int, ...], south: tuple[int, ...], newline: str) -> str:
    nodes = parse(text)
    edits = []
    for key, ids in (("is_korean_state", south + north), ("is_south_korean_state", south), ("is_north_korean_state", north)):
        parent = _named(nodes, key)
        groups = [n for n in parent.children if n.block and n.key == "OR"]
        if len(groups) != 1:
            raise SplitSharedError(f"{key}: expected direct OR membership")
        group = groups[0]
        edits.append((group.start, group.end, _membership_block(text, group, ids, newline)))
    return _splice(text, edits)


def _move_jap_border(text: str, target: int) -> str:
    nodes = parse(text)
    first = _named(nodes, "JAP_test_the_soviets")
    selected = [n for n in walk(nodes) if n.start >= first.start and
                ((n.block and n.key == "918") or
                 (not n.block and n.value == "918" and n.key in {"state", "attacker", "defender"}))]
    count = len(selected)
    if count != 24:
        raise SplitSharedError(f"JAP Soviet border lifecycle expected 24 Hamgyong references, found {count}")
    edits = [(n.start, n.start + len(n.key), str(target)) if n.block
             else (n.end - len(n.value), n.end, str(target)) for n in selected]
    return _splice(text, edits)


