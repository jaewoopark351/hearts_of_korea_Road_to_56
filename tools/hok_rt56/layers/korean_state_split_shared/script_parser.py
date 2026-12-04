#20261203_kpopmodder: Preserve korean_state_split_shared script parser in the legacy public namespace.
class SplitSharedError(ValueError):
    pass


@dataclass
class Node:
    start: int
    end: int
    key: str
    op: str = ""
    value: str = ""
    opening: int | None = None
    closing: int | None = None
    children: list["Node"] = field(default_factory=list)
    parent: "Node | None" = field(default=None, repr=False)

    @property
    def block(self) -> bool:
        return self.opening is not None


def parse(text: str) -> list[Node]:
    """Read assignment/list structure without normalizing any source bytes."""
    tokens = [m for m in TOKEN.finditer(text) if not m.group().startswith("#")]

    def sequence(index: int, parent: Node | None) -> tuple[list[Node], int]:
        nodes: list[Node] = []
        while index < len(tokens) and tokens[index].group() != "}":
            first = tokens[index]
            key = first.group()
            if key == "{":
                raise SplitSharedError(f"unexpected anonymous block at {first.start()}")
            if index + 2 < len(tokens) and tokens[index + 1].group() in {"=", ">", "<", ">=", "<=", "!="}:
                op, value = tokens[index + 1].group(), tokens[index + 2]
                node = Node(first.start(), value.end(), key, op, value.group(), parent=parent)
                index += 3
                if value.group() == "{":
                    node.opening = value.start()
                    node.children, index = sequence(index, node)
                    if index >= len(tokens) or tokens[index].group() != "}":
                        raise SplitSharedError(f"unclosed {key} at {first.start()}")
                    node.closing = tokens[index].start()
                    node.end = tokens[index].end()
                    index += 1
            else:
                node = Node(first.start(), first.end(), key, parent=parent)
                index += 1
            nodes.append(node)
        return nodes, index

    nodes, last = sequence(0, None)
    if last != len(tokens):
        raise SplitSharedError("unmatched closing brace")
    return nodes


def walk(nodes: list[Node]):
    for node in nodes:
        yield node
        yield from walk(node.children)


def _ancestors(node: Node):
    parent = node.parent
    while parent is not None:
        yield parent
        parent = parent.parent


def _indent(text: str, start: int) -> str:
    prefix = text[text.rfind("\n", 0, start) + 1:start]
    return re.match(r"[ \t]*", prefix).group()


def _splice(text: str, edits: list[tuple[int, int, str]]) -> str:
    end = len(text)
    for start, stop, replacement in sorted(edits, reverse=True):
        if not 0 <= start <= stop <= end:
            raise SplitSharedError("overlapping or invalid shared-file edits")
        text = text[:start] + replacement + text[stop:]
        end = start
    return text


