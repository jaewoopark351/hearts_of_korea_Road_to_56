#20261203_kpopmodder: Preserve rt56_host_update ledger rows in the legacy public namespace.
def ledger_bytes(previous: bytes) -> bytes:
    if not LOCK_PATH.is_file():
        return previous
    digest = sha(previous)
    accepted = lock().get('accepted_ledger_revisions', [])
    if digest != lock()['ledger_before_sha256'] and not any(
            row.get('sha256') == digest and row.get('previous_sha256') == lock()['ledger_before_sha256']
            and row.get('runtime_path') == CIVIC for row in accepted):
        raise ValueError('host transition predecessor ledger drift')
    lines = previous.splitlines(keepends=True)
    reader = csv.DictReader(io.StringIO(previous.decode('utf-8'), newline=''))
    fields = reader.fieldnames
    reader.fieldnames
    start = reader.line_num
    rows, raw = [], []
    for row in reader:
        rows.append(row)
        raw.append(b''.join(lines[start:reader.line_num]))
        start = reader.line_num
    #20261109_kpopmodder: Reverse the single approved output cell and require the complete old predecessor ledger hash.
    if digest != lock()['ledger_before_sha256']:
        bridge = lock()['approved_runtime_revisions'][CIVIC]
        proof, matches = [lines[0]], 0
        for row, original in zip(rows, raw):
            if row['output_path'] == CIVIC:
                if row['output_sha256'] != bridge['sha256']:
                    raise ValueError('civic ledger revision output differs')
                restored = dict(row, output_sha256=bridge['previous_sha256'])
                stream = io.StringIO(newline='')
                csv.DictWriter(stream, fieldnames=fields, lineterminator='\n').writerow(restored)
                proof.append(stream.getvalue().encode('utf-8'))
                matches += 1
            else:
                proof.append(original)
        if len(accepted) != 1 or matches != 1 or sha(b''.join(proof)) != lock()['ledger_before_sha256']:
            raise ValueError('civic ledger revision changes more than its approved output cell')
    originals = [dict(row) for row in rows]
    for name, record in lock()['outputs'].items():
        matches = [row for row in rows if row['output_path'] == name]
        if len(matches) != 1 or matches[0]['output_sha256'] != record['previous_sha256']:
            raise ValueError(f'host transition ledger ancestor drift: {name}')
        row = matches[0]
        row.update(output_sha256=record['sha256'], rt56_base_sha256=record['host_sha256'],
                   integration_class='THREE_WAY_MERGE', status='GENERATED', exact_path_rt56_collision='yes')
        row['reason'] += '; 2026-11-08 RT56 host transition 7553774178744855191 -> 1963361040482473746; tools/rt56_host_update_lock.json; prior_output=' + record['previous_sha256']
    chunks = [lines[0]]
    for old, new, source in zip(originals, rows, raw):
        if old == new:
            chunks.append(source)
        else:
            stream = io.StringIO(newline='')
            csv.DictWriter(stream, fieldnames=fields, lineterminator='\n').writerow(new)
            chunks.append(stream.getvalue().encode('utf-8'))
    return b''.join(chunks)


