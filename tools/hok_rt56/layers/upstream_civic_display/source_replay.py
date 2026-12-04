#20261203_kpopmodder: Preserve upstream_civic_display source replay in the legacy public namespace.
def _before_code(relative: str, after: str) -> str:
    metadata_count, note_count, before_hash, after_hash = _CODE[relative]
    if hashlib.sha256(after.encode("utf-8")).hexdigest().upper() != after_hash:
        raise ValueError(f"unreviewed civic display source: {relative}")
    before = _note(after, _NUMERIC_NOTE, note_count)
    metadata = _METADATA.findall(before)
    if len(metadata) != metadata_count or not set(metadata) <= set(_KEYS[5:]):
        raise ValueError(f"unreviewed civic numeric metadata: {relative}")
    before = _METADATA.sub("", before)
    if relative == "events/HOK_KOR_civic_events.txt":
        events = re.split(r"(?m)(?=^country_event = \{\n)", after)
        found = {}
        for event in events:
            event_id = re.search(r"(?m)^\tid = HOK_KOR_CIVIC\.(\d+)$", event)
            if event_id and _SYNC in event:
                found[int(event_id[1])] = event.count(_SYNC)
        if found != {1: 1, 2: 3, 11: 1, 12: 3}:
            raise ValueError("civic sync wrappers extend beyond the eight reviewed calls")
        before = _note(before, _SYNC_NOTE, 8)
        before = before.replace(_SYNC, "HOK_KOR_sync_civic_state = yes")
    if hashlib.sha256(before.encode("utf-8")).hexdigest().upper() != before_hash:
        raise ValueError(f"civic donor changed outside the reviewed display delta: {relative}")
    return before


def _replay(target: str, before: str, after: str) -> str:
    old, new = before.splitlines(keepends=True), after.splitlines(keepends=True)
    edits = []
    for tag, i, j, a, b in difflib.SequenceMatcher(None, old, new, autojunk=False).get_opcodes():
        if tag == "equal":
            continue
        for context in (0, 1, 3, 6, 12, 24, 48, 96):
            left, right = max(0, i - context), min(len(old), j + context)
            anchor = "".join(old[left:right])
            if anchor and target.count(anchor) == 1:
                start = target.index(anchor) + len("".join(old[left:i]))
                end = start + len("".join(old[i:j]))
                edits.append((start, end, "".join(new[a:b])))
                break
        else:
            raise ValueError("civic display delta has no unique unchanged port anchor")
    for (start, end, _), (next_start, _, _) in zip(edits, edits[1:]):
        if end > next_start:
            raise ValueError("overlapping civic display edits")
    for start, end, replacement in reversed(edits):
        target = target[:start] + replacement + target[end:]
    return target


