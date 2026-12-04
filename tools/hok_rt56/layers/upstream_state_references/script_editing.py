#20261203_kpopmodder: Preserve upstream_state_references script editing in the legacy public namespace.
def _decode(data: bytes) -> tuple[str, bytes]:
    bom = b"\xef\xbb\xbf" if data.startswith(b"\xef\xbb\xbf") else b""
    return data[len(bom):].decode("utf-8"), bom


def _newline(text: str) -> str:
    return "\r\n" if "\r\n" in text else "\n"


def _indent(text: str, position: int) -> str:
    return re.match(r"[ \t]*", text[text.rfind("\n", 0, position) + 1:position]).group()


def _splice(text: str, edits: list[tuple[int, int, str]]) -> str:
    boundary = len(text)
    for start, end, replacement in sorted(edits, reverse=True):
        if not 0 <= start <= end <= boundary:
            raise ValueError("overlapping reference transformations")
        text = text[:start] + replacement + text[end:]
        boundary = start
    return text


def _unique(nodes, predicate, label: str) -> Node:
    selected = [node for node in walk(nodes) if predicate(node)]
    if len(selected) != 1:
        raise ValueError(f"{label}: expected one block, found {len(selected)}")
    return selected[0]


def _block(text: str, identifier: str) -> Node:
    return _unique(parse(text), lambda n: n.block and
        (n.key == identifier or any(c.key == "id" and c.value == identifier for c in n.children)), identifier)


def _edit_block(text: str, identifier: str, transform) -> str:
    node = _block(text, identifier)
    return text[:node.start] + transform(text[node.start:node.end]) + text[node.end:]


def _insert_after_line(text: str, node: Node, lines: list[str]) -> tuple[int, int, str]:
    end = text.find("\n", node.end)
    if end < 0:
        raise ValueError("reference anchor has no following line")
    # An anchor occupying a line with a parent closing brace is not safe to
    # extend.  The reviewed old lists have one assignment/block per line.
    tail = text[node.end:end].strip()
    if tail and not tail.startswith("#"):
        raise ValueError(f"reference anchor has an unexpected line tail: {tail!r}")
    newline = _newline(text)
    indent = _indent(text, node.start)
    return end + 1, end + 1, "".join(indent + line + newline for line in lines)


