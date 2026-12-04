#20261203_kpopmodder: Preserve check_rt56_host_update script queries in the legacy public namespace.
def sha(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest().upper()


def replace_entry(nodes: tuple[Entry, ...], original: Entry, replacement: Entry | None) -> tuple[Entry, ...]:
    result = []
    for node in nodes:
        if node == original:
            if replacement is not None:
                result.append(replacement)
        elif isinstance(node.value, tuple):
            result.append(Entry(node.key, node.op, replace_entry(node.value, original, replacement)))
        else:
            result.append(node)
    return tuple(result)


def resistance_selector(nodes: tuple[Entry, ...]) -> Entry:
    candidates = []
    for _, node in walk(nodes):
        if node.key != "every_state" or not isinstance(node.value, tuple):
            continue
        grants = select(node.value, "add_dynamic_modifier")
        if any(Entry("modifier", "=", "KOR_resistance_against_colonial_rule_dm") in children(grant) for grant in grants):
            candidates.append(one(children(one(node.value, "limit")), "OR"))
    if len(candidates) != 1:
        raise ValueError(f"expected one Korean resistance-DM selector, found {len(candidates)}")
    return candidates[0]


