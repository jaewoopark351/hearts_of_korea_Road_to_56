#20261203_kpopmodder: Preserve review_followup ledger rows in the legacy public namespace.
def ledger_bytes(previous: bytes) -> bytes:
    """Change exactly four output cells/reasons; retain inherited attribution."""
    from english_terminology import historical_bytes as terminology_historical
    lines = previous.splitlines(keepends=True)
    reader = csv.DictReader(io.StringIO(previous.decode('utf-8'), newline=''))
    fields = reader.fieldnames
    reader.fieldnames
    start = reader.line_num
    chunks = [lines[0]]
    touched = set()
    for row in reader:
        raw = b''.join(lines[start:reader.line_num])
        start = reader.line_num
        name = row['output_path']
        record = lock()['outputs'].get(name)
        if not record:
            chunks.append(raw)
            continue
        if name in touched or row['integration_class'] != record['classification']:
            raise ValueError(f'follow-up ledger ownership drift: {name}')
        touched.add(name)
        reason = ('; 2026-11-09 bounded review follow-up: tools/hok_review_followup_lock.json; '
                  f'previous_output_sha256={record["previous_sha256"]}; '
                  'civic numeric display or one inland floating-harbor marker; original authorship retained')
        #20261109_kpopmodder: An idempotent ledger call must still reject independently changed runtime bytes.
        if sha(terminology_historical(name, (ROOT / name).read_bytes())) != record['sha256']:
            raise ValueError(f'follow-up ledger runtime differs: {name}')
        if row['output_sha256'] == record['sha256'] and row['reason'].endswith(reason):
            chunks.append(raw)
            continue
        if row['output_sha256'] != record['previous_sha256']:
            raise ValueError(f'follow-up ledger predecessor hash drift: {name}')
        row['output_sha256'] = record['sha256']
        row['reason'] += reason
        stream = io.StringIO(newline='')
        csv.DictWriter(stream, fieldnames=fields, lineterminator='\n').writerow(row)
        chunks.append(stream.getvalue().encode('utf-8'))
    if touched != PATHS:
        raise ValueError('follow-up ledger missing reviewed outputs')
    return b''.join(chunks)


