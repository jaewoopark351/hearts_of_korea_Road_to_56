#20261203_kpopmodder: Preserve upstream_us_defense ledger rows in the legacy public namespace.
def ledger_bytes(previous: bytes) -> bytes:
    #20261114_kpopmodder: Preserve the bilateral ledger pin beneath the proven later commander focus tooltip.
    from upstream_commanders import historical_bytes as commander_historical
    outputs, config = build_outputs(), lock()
    if any(commander_historical(name, (ROOT / name).read_bytes()) != data for name, data in outputs.items()):
        raise ValueError('US defence ledger/runtime mismatch')
    reader = csv.DictReader(io.StringIO(previous.decode('utf-8'), newline=''))
    fields = reader.fieldnames
    if not fields or not {'source_path', 'output_path', 'output_sha256', 'integration_class', 'reason', 'status'} <= set(fields):
        raise ValueError('US defence ledger schema drift')
    lines, start, seen = previous.splitlines(keepends=True), reader.line_num, set()
    chunks = [b''.join(lines[:start])]
    reason = '; 2026-11-11 Korean-American defence sharing: tools/hok_us_defense_update_lock.json; original HOK authorship retained'
    def encoded(row):
        stream = io.StringIO(newline='')
        csv.DictWriter(stream, fieldnames=fields, lineterminator='\n').writerow(row)
        return stream.getvalue().encode('utf-8')
    def addition(name):
        source, record = manifest()['sources'][name], config['outputs'][name]
        row = {field: '' for field in fields}
        values = dict(source_path=name, output_path=name, integration_class=record['classification'], status='SHIPPED',
                      exact_path_rt56_collision='no', output_sha256=record['sha256'], donor_sha256=source['sha256'],
                      donor_source_sha256=source['sha256'], donor_source_commit=config['source_commit'],
                      donor_source_checkout='reviewed-working-tree-snapshot', reason=reason.lstrip('; ') + '; source_kind=reviewed-working-tree-snapshot' +
                      f'; source_snapshot=docs/upstream/hok-us-defense-update-20261111/{source["snapshot"]}')
        if name == ENGLISH:
            tr = manifest()['translation']
            values['reason'] += f'; English source={tr["source_root"]}; source_kind={tr["source_kind"]}; commit={tr["source_commit"]}; sha256={tr["sha256"]}; translation authorship retained'
            values.update(english_translation_source_commit=tr['source_commit'], english_translation_source_relative=ENGLISH,
                          english_translation_source_sha256=tr['sha256'], english_translation_classification=record['classification'],
                          english_translation_source_snapshot_path='docs/upstream/hok-us-defense-update-20261111/' + tr['snapshot'],
                          english_translation_lock='tools/hok_us_defense_update_lock.json')
        row.update({key:value for key,value in values.items() if key in row})
        return row
    for row in reader:
        raw, start = b''.join(lines[start:reader.line_num]), reader.line_num
        name = row['output_path']
        if name not in PATHS: chunks.append(raw); continue
        if name in seen: raise ValueError(f'duplicate US defence ledger output: {name}')
        seen.add(name)
        if name not in OLD:
            if row != addition(name): raise ValueError(f'US defence addition ledger drift: {name}')
        else:
            record = config['outputs'][name]
            suffix = reason + '; previous_output_sha256=' + record['previous_sha256']
            if row['integration_class'] != record['classification']: raise ValueError(f'US defence ownership drift: {name}')
            if row['output_sha256'] != record['sha256'] or not row['reason'].endswith(suffix):
                if row['output_sha256'] != record['previous_sha256'] or reason in row['reason']:
                    raise ValueError(f'US defence ledger predecessor drift: {name}')
                row['output_sha256'], row['reason'] = record['sha256'], row['reason'] + suffix
                raw = encoded(row)
        chunks.append(raw)
    if not OLD <= seen: raise ValueError('US defence ledger missing existing rows')
    for name in sorted(PATHS - seen): chunks.append(encoded(addition(name)))
    return b''.join(chunks)


