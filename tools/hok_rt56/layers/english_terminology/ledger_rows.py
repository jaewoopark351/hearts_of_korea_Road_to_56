#20261203_kpopmodder: Preserve english_terminology ledger rows in the legacy public namespace.
def ledger_bytes(previous: bytes) -> bytes:
    """Retain earlier attribution and update only the eight reviewed output rows."""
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
            raise ValueError(f'English terminology ledger ownership drift: {name}')
        touched.add(name)
        reason = ('; 2026-11-09 English terminology: tools/hok_english_terminology_lock.json; '
                  f'previous_output_sha256={record["previous_sha256"]}; '
                  'corporate oligarchs as power-holders and conglomerates as companies; original authorship retained')
        if (ROOT / name).read_bytes() != build_outputs()[name]:
            raise ValueError(f'English terminology ledger runtime differs: {name}')
        if row['output_sha256'] == record['sha256'] and row['reason'].endswith(reason):
            chunks.append(raw)
            continue
        if row['output_sha256'] != record['previous_sha256']:
            raise ValueError(f'English terminology ledger predecessor hash drift: {name}')
        row['output_sha256'] = record['sha256']
        row['reason'] += reason
        stream = io.StringIO(newline='')
        csv.DictWriter(stream, fieldnames=fields, lineterminator='\n').writerow(row)
        chunks.append(stream.getvalue().encode('utf-8'))
    if touched != PATHS:
        raise ValueError('English terminology ledger missing reviewed outputs')
    return b''.join(chunks)


