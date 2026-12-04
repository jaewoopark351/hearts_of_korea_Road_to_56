#20261203_kpopmodder: Preserve korean_state_split_content script editing in the legacy public namespace.
def _text(data: bytes) -> str:
    return data.decode("utf-8").replace("\r\n", "\n")


def _encode(text: str, template: bytes) -> bytes:
    newline = "\r\n" if b"\r\n" in template else "\n"
    return text.replace("\n", newline).encode("utf-8")


def _map_text(text: str, mapping: dict[int, int]) -> str:
    # Names such as HOK_KOR_STATE_1086 are stable logical IDs, not numeric scopes.
    return _NUMBER.sub(lambda m: str(mapping[int(m.group())]) if int(m.group()) in mapping else m.group(), text)


def _inputs(relative: str, before: bytes | None, after: bytes | None,
            mapping: dict[int, int] | None) -> tuple[bytes, bytes, dict[int, int]]:
    if before is None or after is None or mapping is None:
        from korean_state_split import read_before, read_after, state_mapping
        before = read_before(relative) if before is None else before
        after = read_after(relative) if after is None else after
        mapping = state_mapping() if mapping is None else mapping
    return before, after, mapping


def _apply_hunks(relative: str, data: bytes, before: bytes, after: bytes,
                 mapping: dict[int, int], reverse: bool) -> bytes:
    old = _map_text(_text(before), mapping)
    new = _map_text(_text(after), mapping)
    if reverse:
        old, new = new, old
    target = _text(data)
    old_lines, new_lines = old.splitlines(keepends=True), new.splitlines(keepends=True)
    edits = []
    for index, (tag, i, j, a, b) in enumerate(
            difflib.SequenceMatcher(None, old_lines, new_lines, autojunk=False).get_opcodes(), 1):
        if tag == "equal":
            continue
        for context in (0, 1, 3, 6, 12, 24, 48, 96):
            left, right = max(0, i - context), min(len(old_lines), j + context)
            anchor = "".join(old_lines[left:right])
            if anchor and target.count(anchor) == 1:
                start = target.index(anchor) + len("".join(old_lines[left:i]))
                edits.append((start, start + len("".join(old_lines[i:j])),
                              "".join(new_lines[a:b])))
                break
        else:
            raise ValueError(f"state-split content hunk {relative} #{index}: no unique exact anchor")
    for start, end, replacement in sorted(edits, reverse=True):
        target = target[:start] + replacement + target[end:]
    return _encode(target, data)


