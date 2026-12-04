#20261203_kpopmodder: Preserve upstream_content_update ledger rows in the legacy public namespace.
def ledger_bytes(previous: bytes) -> bytes:
    """Retain historical provenance and change only independently locked outputs."""
    if not LOCK_PATH.exists():
        return previous
    config = lock()
    if sha(previous)!=config['ledger_before_sha256']:
        raise ValueError('November predecessor ledger drift')
    reader=csv.DictReader(io.StringIO(previous.decode('utf-8'),newline=''))
    fields=reader.fieldnames
    #20261108_kpopmodder: Retain byte-exact CSV rows outside the explicitly changed output set.
    lines=previous.splitlines(keepends=True)
    reader.fieldnames
    start=reader.line_num
    raw_rows=[]
    rows=[]
    for row in reader:
        rows.append(row)
        raw_rows.append(b''.join(lines[start:reader.line_num]))
        start=reader.line_num
    originals=[dict(row) for row in rows]
    for relative,record in config['outputs'].items():
        actual=(ROOT/relative).read_bytes()
        #20261109_kpopmodder: Keep the November provenance layer on its exact ancestor before the later ledger delta.
        from review_followup import historical_bytes as review_historical
        actual=review_historical(relative,actual)
        if sha(actual)!=record['sha256']:
            raise ValueError(f'November ledger output drift: {relative}')
        matches=[row for row in rows if relative in row['output_path'].split(' | ')]
        if len(matches)>1:
            raise ValueError(f'November ambiguous ledger output: {relative}')
        if matches:
            row=matches[0]
            if row['output_sha256']!=record.get('previous_sha256'):
                raise ValueError(f'November lost prior ledger provenance: {relative}')
        else:
            if any(row['source_path']==relative for row in rows):
                raise ValueError(f'November duplicate ledger source: {relative}')
            row={field:'' for field in fields}
            row.update(source_path=relative,output_path=relative)
            rows.append(row)
        row.update(integration_class=record['classification'],output_sha256=record['sha256'],
                   status='GENERATED' if record['classification']=='THREE_WAY_MERGE' else 'SHIPPED',
                   exact_path_rt56_collision='yes' if (RT56/relative).is_file() else 'no')
        if record.get('host_provider')=='RT56':
            row['rt56_base_sha256']=record['host_sha256']
        provenance=record.get('source_path')
        if provenance:
            source=config['source_records'][provenance]
            row.update(previous_source_commit=row.get('donor_source_commit',''),
                       previous_source_sha256=row.get('donor_source_sha256',''),
                       donor_source_commit=config['source_commit'],donor_source_blob=source['git_blob'],
                       donor_sha256=source['sha256'],donor_source_sha256=source['sha256'],
                       donor_source_checkout='reviewed immutable November Git input')
        row['reason'] += ('; 2026-11-08 HOK content integration: lock=tools/hok_upstream_content_lock.json; '
                          f'previous_output_sha256={record.get("previous_sha256") or ""}; '
                          f'source={provenance or record.get("host_provider", "port")}; '
                          'CNDP/display/reference ownership and validation: docs/implementation/2026-11-08-hok-upstream-content-port.md')
    chunks=[lines[0]]
    for index,row in enumerate(rows):
        if index<len(originals) and row==originals[index]:
            chunks.append(raw_rows[index])
            continue
        stream=io.StringIO(newline='')
        csv.DictWriter(stream,fieldnames=fields,lineterminator='\n').writerow(row)
        chunks.append(stream.getvalue().encode('utf-8'))
    return b''.join(chunks)

