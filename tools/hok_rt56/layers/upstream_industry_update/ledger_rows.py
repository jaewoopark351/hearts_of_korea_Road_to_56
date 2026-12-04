#20261203_kpopmodder: Preserve upstream_industry_update ledger rows in the legacy public namespace.
def ledger_bytes(previous: bytes) -> bytes:
    #20261111_kpopmodder: Preserve this historical ledger contract under the exact later bilateral-defense output.
    from upstream_us_defense import historical_bytes as defense_historical
    lines = previous.splitlines(keepends=True)
    reader = csv.DictReader(io.StringIO(previous.decode('utf-8'), newline=''))
    fields = reader.fieldnames
    start, chunks, touched = reader.line_num, [lines[0]], set()
    for row in reader:
        raw = b''.join(lines[start:reader.line_num])
        start = reader.line_num
        name = row['output_path']
        record = lock()['outputs'].get(name)
        if record is None:
            chunks.append(raw)
            continue
        if name in touched or row['integration_class'] != record['classification']:
            raise ValueError(f'industry ledger ownership drift: {name}')
        touched.add(name)
        reason = ('; 2026-11-10 selected donor industry update: tools/hok_industry_update_lock.json; '
                  f'previous_output_sha256={record["previous_sha256"]}; '
                  'independent provincial investments and selected successor-state rewards; original authorship retained')
        if fission_historical(name, defense_historical(name, (ROOT / name).read_bytes())) != build_outputs()[name]:
            raise ValueError(f'industry ledger runtime differs: {name}')
        if row['output_sha256'] == record['sha256'] and row['reason'].endswith(reason):
            chunks.append(raw)
            continue
        if row['output_sha256'] != record['previous_sha256']:
            raise ValueError(f'industry ledger predecessor hash drift: {name}')
        row['output_sha256'] = record['sha256']
        row['reason'] += reason
        stream = io.StringIO(newline='')
        csv.DictWriter(stream, fieldnames=fields, lineterminator='\n').writerow(row)
        chunks.append(stream.getvalue().encode('utf-8'))
    if touched != PATHS: raise ValueError('industry ledger missing reviewed outputs')
    return b''.join(chunks)


#20261111_kpopmodder: Append one provenance revision after the unchanged equipment ledger, preserving every other row.
def fission_ledger_bytes(previous: bytes) -> bytes:
    config = fission_lock()
    #20261111_kpopmodder: Enforce the old fission provenance before the new defense row revision is appended.
    from upstream_us_defense import historical_bytes as defense_historical
    if defense_historical(FOCUS, (ROOT / FOCUS).read_bytes()) != current_outputs()[FOCUS]:
        raise ValueError('fission ledger runtime mismatch')
    lines = previous.splitlines(keepends=True)
    reader = csv.DictReader(io.StringIO(previous.decode('utf-8'), newline=''))
    fields = reader.fieldnames
    start, chunks, touched = reader.line_num, [lines[0]], 0
    reason = ('; 2026-11-11 selected donor nuclear research bonus: tools/hok_fission_update_lock.json; '
              f'previous_output_sha256={config["previous_sha256"]}; '
              'one 150% nuclear research bonus with existing two-year ahead reduction; original HOK authorship retained')
    for row in reader:
        raw = b''.join(lines[start:reader.line_num])
        start = reader.line_num
        if row['output_path'] != FOCUS:
            chunks.append(raw)
            continue
        touched += 1
        if row['integration_class'] != config['classification']:
            raise ValueError('fission ledger ownership drift')
        if row['output_sha256'] == config['sha256'] and row['reason'].endswith(reason):
            chunks.append(raw)
            continue
        if row['output_sha256'] != config['previous_sha256'] or reason in row['reason']:
            raise ValueError('fission ledger predecessor drift')
        row['output_sha256'] = config['sha256']
        row['reason'] += reason
        stream = io.StringIO(newline='')
        csv.DictWriter(stream, fieldnames=fields, lineterminator='\n').writerow(row)
        chunks.append(stream.getvalue().encode('utf-8'))
    if touched != 1: raise ValueError('fission ledger target is not unique')
    return b''.join(chunks)


