#20261203_kpopmodder: Preserve korean_state_split_shared condition queries in the legacy public namespace.
def _condition(node: Node) -> bool:
    for ancestor in _ancestors(node):
        key = ancestor.key.lower()
        if key in CONDITION_CONTEXTS:
            return True
        if key in EFFECT_CONTEXTS:
            return False
    return False


def _scope_clone(block: str, old: int, new: int) -> str:
    return re.sub(rf"^{old}(?=\s*=)", str(new), block, count=1)


def _rename_region(text: str, old: int, new: int) -> str:
    edits = []
    for node in walk(parse(text)):
        if node.block and node.key == str(old):
            edits.append((node.start, node.start + len(node.key), str(new)))
        elif not node.block and node.op == "=" and node.value == str(old) and node.key in CONDITIONS | TRANSFERS | {"state", "attacker", "defender"}:
            end = node.end
            edits.append((end - len(node.value), end, str(new)))
    return _splice(text, edits)


def _named(nodes: list[Node], key: str) -> Node:
    matches = [n for n in walk(nodes) if n.block and n.key == key]
    if len(matches) != 1:
        raise SplitSharedError(f"expected one {key}, found {len(matches)}")
    return matches[0]


def _membership_block(text: str, node: Node, ids: tuple[int, ...], newline: str) -> str:
    indent = _indent(text, node.start)
    return (f"{node.key} = {{{newline}" +
            "".join(f"{indent}\tstate = {state}{newline}" for state in ids) + f"{indent}}}")


