#20261203_kpopmodder: Preserve upstream_democratic_support ledger rows in the legacy public namespace.
def ledger_bytes(previous: bytes) -> bytes:
    outputs = build_outputs()
    if any((ROOT / name).read_bytes() != data for name,data in outputs.items()):
        raise ValueError('democratic ledger/runtime mismatch')
    reader = csv.DictReader(io.StringIO(previous.decode('utf-8'), newline=''))
    fields = reader.fieldnames
    if not fields: raise ValueError('democratic ledger schema absent')
    lines, chunks, seen = previous.splitlines(keepends=True), [], set()
    start = reader.line_num
    chunks.append(b''.join(lines[:start]))
    reason = '; 2026-11-20 democratic support: tools/hok_democratic_support_lock.json; original HOK authorship retained'
    def encoded(row):
        stream = io.StringIO(newline='')
        csv.DictWriter(stream,fieldnames=fields,lineterminator='\n').writerow(row)
        return stream.getvalue().encode()
    def addition(name, *, pre_adaptation=False):
        record, source_record = lock()['outputs'][name], manifest()['sources'][name]['after']
        row = {field:'' for field in fields}
        values = dict(source_path=name,output_path=name,integration_class=record['classification'],status='SHIPPED',
            exact_path_rt56_collision='no',output_sha256=record['sha256'],donor_sha256=source_record['sha256'],
            donor_source_sha256=source_record['sha256'],donor_source_commit=lock()['source_commit'],
            donor_source_checkout='reviewed-clean-checkout',reason=reason.lstrip('; ') + '; previous_output_sha256=None'
                + '; source_snapshot=docs/upstream/hok-democratic-support-20261120/' + source_record['snapshot'])
        if name == JAPANESE_EFFECTS:
            if pre_adaptation:
                values['output_sha256'] = record['integration_predecessor_sha256']
            else:
                values['reason'] += ('; source_adaptation=' + record['source_adaptation']
                    + '; prior_integration_sha256=' + record['integration_predecessor_sha256'])
        row.update({key:value for key,value in values.items() if key in row})
        return row
    for row in reader:
        raw, start = b''.join(lines[start:reader.line_num]), reader.line_num
        selected = set(row['output_path'].split(' | ')) & PATHS
        if not selected: chunks.append(raw); continue
        if len(selected) != 1: raise ValueError('ambiguous democratic ledger output')
        name = selected.pop()
        record = lock()['outputs'][name]
        if name in seen: raise ValueError(f'duplicate democratic ledger output: {name}')
        seen.add(name)
        if name not in OLD:
            final_row = addition(name)
            if row == final_row:
                chunks.append(raw)
            elif name == JAPANESE_EFFECTS and row == addition(name, pre_adaptation=True):
                chunks.append(encoded(final_row))
            else:
                raise ValueError(f'democratic addition provenance drift: {name}')
            continue
        current = row['output_sha256']
        suffix = reason + '; previous_output_sha256=' + str(record.get('previous_sha256'))
        if current == record['sha256'] and row['reason'].endswith(suffix): chunks.append(raw); continue
        if name not in OLD or current != record['previous_sha256']:
            raise ValueError(f'democratic ledger predecessor drift: {name}')
        row['output_sha256'],row['reason'] = record['sha256'], row['reason'] + suffix
        chunks.append(encoded(row))
    if not OLD <= seen: raise ValueError('democratic ledger existing rows missing')
    for name in sorted(PATHS - seen):
        chunks.append(encoded(addition(name)))
    return b''.join(chunks)


