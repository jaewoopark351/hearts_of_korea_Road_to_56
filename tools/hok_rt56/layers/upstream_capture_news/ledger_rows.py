#20261203_kpopmodder: Preserve upstream_capture_news ledger rows in the legacy public namespace.
def ledger_bytes(previous: bytes) -> bytes:
    record = lock()['outputs'][EVENTS]
    if (ROOT / EVENTS).read_bytes() != build_outputs()[EVENTS]:
        raise ValueError('capture-news ledger/runtime mismatch')
    reader = csv.DictReader(io.StringIO(previous.decode('utf-8'), newline=''))
    fields = reader.fieldnames
    if not fields or not {'source_path', 'output_path', 'output_sha256', 'reason', 'integration_class'} <= set(fields):
        raise ValueError('capture-news ledger schema drift')
    lines, start, seen = previous.splitlines(keepends=True), reader.line_num, False
    chunks = [b''.join(lines[:start])]
    suffix = ('; 2026-11-12 selected donor city-capture news: tools/hok_capture_news_update_lock.json'
              '; donor=cdc022eee15fbf7404d4cb30cf2d0102d29e550c; RT56 city parents=608/1114/1116'
              '; previous_output_sha256=' + record['previous_sha256'] + '; original HOK authorship retained')
    for row in reader:
        raw, start = b''.join(lines[start:reader.line_num]), reader.line_num
        if row['output_path'] != EVENTS: chunks.append(raw); continue
        if seen or row['source_path'] != EVENTS or row['integration_class'] != record['classification']:
            raise ValueError('capture-news ledger ownership drift')
        seen = True
        if row['output_sha256'] == record['sha256'] and row['reason'].endswith(suffix):
            chunks.append(raw); continue
        if row['output_sha256'] != record['previous_sha256'] or suffix in row['reason']:
            raise ValueError('capture-news ledger predecessor drift')
        row['output_sha256'], row['reason'] = record['sha256'], row['reason'] + suffix
        stream = io.StringIO(newline='')
        newline = '\r\n' if raw.endswith(b'\r\n') else '\n'
        csv.DictWriter(stream, fieldnames=fields, lineterminator=newline).writerow(row)
        chunks.append(stream.getvalue().encode('utf-8'))
    if not seen: raise ValueError('capture-news ledger row missing')
    return b''.join(chunks)


