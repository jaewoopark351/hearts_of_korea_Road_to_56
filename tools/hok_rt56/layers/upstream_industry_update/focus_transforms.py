#20261203_kpopmodder: Preserve upstream_industry_update focus transforms in the legacy public namespace.
def apply_focus(before: bytes) -> bytes:
    text = before.decode('utf-8').replace('\r\n', '\n')
    donor_before = map_states(source_text('donor_head', FOCUS))
    donor_after = map_states(source_text('donor_worktree', FOCUS))
    for focus_id in FOCUS_IDS:
        old_start, old_end = reward(donor_before, focus_id)
        new_start, new_end = reward(donor_after, focus_id)
        start, end = reward(text, focus_id)
        if text[start:end] != donor_before[old_start:old_end]:
            raise ValueError(f'industry focus predecessor drift: {focus_id}')
        new = donor_after[new_start:new_end]
        if focus_id.startswith('KOR_'):
            new = '\t\t#20261110_kpopmodder: Apply the donor reward to each approved successor state.\n' + new
        text = text[:start] + new + text[end:]
    newline = b'\r\n' if b'\r\n' in before else b'\n'
    return text.encode('utf-8').replace(b'\n', newline)


