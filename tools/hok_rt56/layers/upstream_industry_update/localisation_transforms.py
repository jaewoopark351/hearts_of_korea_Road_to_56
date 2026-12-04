#20261203_kpopmodder: Preserve upstream_industry_update localisation transforms in the legacy public namespace.
def apply_locale(name: str, before: bytes) -> bytes:
    text = before.decode('utf-8-sig').replace('\r\n', '\n')
    edits = lock()['locale_edits'][name]
    before_source = {m[2]:m[3] for m in ROW.finditer(source_text('donor_head', KOREAN))}
    after_source = list(ROW.finditer(source_text('donor_worktree', KOREAN)))
    changed = {m[2] for m in after_source if before_source.get(m[2]) != m[3]}
    if set(edits) != changed or len(changed) != 16:
        raise ValueError(f'industry localisation source inventory drift: {name}')
    for source in after_source:
        key = source[2]
        if key not in edits: continue
        edit = edits[key]
        if name == KOREAN and edit['after'] != source[3]:
            raise ValueError(f'industry Korean source meaning drift: {key}')
        matches = [m for m in ROW.finditer(text) if m[2] == key]
        if edit['before'] is not None:
            if len(matches) != 1 or matches[0][3] != edit['before']:
                raise ValueError(f'industry localisation predecessor drift: {key}')
            match = matches[0]
            text = text[:match.start(3)] + edit['after'] + text[match.end(3):]
        else:
            if matches: raise ValueError(f'industry duplicate new localisation key: {key}')
            previous_key = after_source[after_source.index(source)-1][2]
            anchor = [m for m in ROW.finditer(text) if m[2] == previous_key]
            if len(anchor) != 1: raise ValueError(f'industry new-key anchor missing: {key}')
            at = anchor[0].end()
            text = text[:at] + '\n ' + key + ':0 "' + edit['after'] + '"' + text[at:]
    header, rest = text.split('\n', 1)
    text = header + '\n#20261110_kpopmodder: Describe the separate northern and southern state industry projects.\n' + rest
    newline = b'\r\n' if b'\r\n' in before else b'\n'
    return text.encode('utf-8-sig').replace(b'\n', newline)


