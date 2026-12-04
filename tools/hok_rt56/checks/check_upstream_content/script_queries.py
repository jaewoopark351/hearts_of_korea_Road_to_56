#20261203_kpopmodder: Preserve check_upstream_content script queries in the legacy public namespace.
def children(entry: Entry) -> tuple[Entry, ...]:
    if not isinstance(entry.value, tuple):
        raise ValueError(f"expected a block: {entry.key}")
    return entry.value


def select(nodes: tuple[Entry, ...], key: str) -> list[Entry]:
    return [n for n in nodes if n.key == key]


def one(nodes: tuple[Entry, ...], key: str) -> Entry:
    found = select(nodes, key)
    if len(found) != 1:
        raise ValueError(f"expected one {key}, found {len(found)}")
    return found[0]


def scalar(node: Entry) -> str:
    if not isinstance(node.value, str):
        raise ValueError(f"expected scalar: {node.key}")
    return node.value[1:-1] if node.value.startswith('"') else node.value


def walk(nodes: tuple[Entry, ...], path: tuple[str, ...] = ()) -> Iterator[tuple[tuple[str, ...], Entry]]:
    for node in nodes:
        yield path, node
        if isinstance(node.value, tuple):
            yield from walk(node.value, path + ((node.key or "[]"),))


def identified(nodes: tuple[Entry, ...], key: str) -> dict[str, Entry]:
    found = [n for path, n in walk(nodes) if n.key == key and isinstance(n.value, tuple)
             and (key != "country_event" or not path)
             and (key != "focus" or path in ((), ("focus_tree",)))]
    result = {scalar(one(children(n), "id")): n for n in found}
    if len(result) != len(found):
        raise ValueError(f"duplicate {key} IDs")
    return result


def rewrite(nodes: tuple[Entry, ...], operation: Callable[[Entry], Entry | None]) -> tuple[Entry, ...]:
    result = []
    for node in nodes:
        if isinstance(node.value, tuple):
            node = Entry(node.key, node.op, rewrite(node.value, operation))
        replacement = operation(node)
        if replacement is not None:
            result.append(replacement)
    return tuple(result)


