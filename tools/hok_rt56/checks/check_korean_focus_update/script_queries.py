#20261203_kpopmodder: Preserve check_korean_focus_update script queries in the legacy public namespace.
def children(block: Block, key: str) -> list[Block]:
    return [entry.value for entry in block if entry.key == key and isinstance(entry.value, tuple)]


def one(block: Block, key: str) -> Block:
    found = children(block, key)
    require(len(found) == 1, f"expected one {key} block, got {len(found)}")
    return found[0]


def scalar(block: Block, key: str) -> str:
    found = [entry.value for entry in block if entry.key == key and isinstance(entry.value, str)]
    require(len(found) == 1, f"expected one scalar {key}, got {found}")
    return found[0]


def walk(block: Block):
    for entry in block:
        yield entry
        if isinstance(entry.value, tuple):
            yield from walk(entry.value)


def named(block: Block) -> dict[str, Block]:
    entries = [entry for entry in block if isinstance(entry.value, tuple)]
    require(len({entry.key for entry in entries}) == len(entries), "duplicate named definition")
    return {entry.key: entry.value for entry in entries}


def focus_blocks(block: Block) -> dict[str, Block]:
    focuses = children(one(block, "focus_tree"), "focus")
    ids = [scalar(focus, "id") for focus in focuses]
    require(len(set(ids)) == len(ids), "duplicate Korean focus ID")
    return dict(zip(ids, focuses))


def mapped(block: Block) -> Block:
    mapping = {str(old): str(new) for old, new in {**PROVINCE_ID_MAP, **STATE_ID_MAP}.items()}
    return tuple(Entry(mapping.get(entry.key, entry.key), entry.op,
                       mapped(entry.value) if isinstance(entry.value, tuple)
                       else mapping.get(entry.value, entry.value)) for entry in block)


