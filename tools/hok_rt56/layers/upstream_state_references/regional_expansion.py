#20261203_kpopmodder: Preserve upstream_state_references regional expansion in the legacy public namespace.
def _expand_lists(text: str, keys: tuple[str, ...], old: tuple[int, ...], additions: tuple[int, ...], expected: int) -> str:
    edits = []
    groups = 0
    for parent in walk(parse(text)):
        if not parent.block:
            continue
        for key in keys:
            members = [n for n in parent.children if not n.block and n.key == key and n.value.isdigit()]
            if not members:
                continue
            values = tuple(int(n.value) for n in members)
            if set(values) != set(old) or len(values) != len(old):
                raise ValueError(f"unexpected {key} region list: {values}, expected {old}")
            groups += 1
            edits.append(_insert_after_line(text, members[-1], [
                "#20261108_kpopmodder: Include the reviewed RT56 successor states in the same regional path.",
                *[f"{key} = {state}" for state in additions],
            ]))
    if groups != expected:
        raise ValueError(f"region {old}: expected {expected} lists, found {groups}")
    return _splice(text, edits)


def _expand_cores(text: str, target: str, anchor: int, additions: tuple[int, ...]) -> str:
    matches = [node for node in walk(parse(text)) if node.block and node.key == str(anchor)
        and any(c.key == "add_core_of" and c.value == target for c in node.children)]
    if len(matches) != 1:
        raise ValueError(f"{target} core anchor {anchor}: expected one, found {len(matches)}")
    for node in walk(parse(text)):
        if node.block and node.key in {str(s) for s in additions} and any(c.key == "add_core_of" and c.value == target for c in node.children):
            raise ValueError(f"{target}: added core already present: {node.key}")
    return _splice(text, [_insert_after_line(text, matches[0], [
        "#20261108_kpopmodder: Preserve the existing regional core policy on its RT56 successors.",
        *[f"{state} = {{ add_core_of = {target} }}" for state in additions],
    ])])


def _replace_once(text: str, before: str, after: str, label: str) -> str:
    if text.count(before) != 1:
        raise ValueError(f"{label}: expected one source fragment, found {text.count(before)}")
    return text.replace(before, after, 1)


