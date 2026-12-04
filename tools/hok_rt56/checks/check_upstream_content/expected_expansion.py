#20261203_kpopmodder: Preserve check_upstream_content expected expansion in the legacy public namespace.
def expand_expected(nodes: tuple[Entry, ...], keys: set[str], previous: set[int], additions: tuple[int, ...]) -> tuple[tuple[Entry, ...], int]:
    """Construct ordered regional expectations from the recorded previous set."""
    result, count = [], 0
    for node in nodes:
        if isinstance(node.value, tuple):
            body, nested_count = expand_expected(node.value, keys, previous, additions)
            node = Entry(node.key, node.op, body)
            count += nested_count
        result.append(node)
    for key in keys:
        indices = [i for i, n in enumerate(result) if n.key == key and isinstance(n.value, str) and scalar(n).isdecimal()]
        if indices and {int(scalar(result[i])) for i in indices} == previous and len(indices) == len(previous):
            position = indices[-1] + 1
            result[position:position] = [Entry(key, "=", str(value)) for value in additions]
            count += 1
    return tuple(result), count


