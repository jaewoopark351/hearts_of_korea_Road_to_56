#20261203_kpopmodder: Preserve upstream_industry_update decision transforms in the legacy public namespace.
def apply_decisions(before: bytes) -> bytes:
    text = before.decode('utf-8').replace('\r\n', '\n')
    old = map_states(source_text('donor_head', DECISIONS))
    new = map_states(source_text('donor_worktree', DECISIONS))
    if text.count(old) != 1:
        raise ValueError('industry decision ancestor differs beyond the approved port note')
    updated = text.replace(old, new, 1)
    newline = b'\r\n' if b'\r\n' in before else b'\n'
    return updated.encode('utf-8').replace(b'\n', newline)


