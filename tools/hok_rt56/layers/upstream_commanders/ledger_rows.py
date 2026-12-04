#20261203_kpopmodder: Preserve upstream_commanders ledger rows in the legacy public namespace.
def ledger_bytes(previous: bytes) -> bytes:
    #20261120_kpopmodder: Keep commander provenance beneath the independently verified democratic layer.
    from upstream_democratic_support import historical_bytes as democratic_historical
    config, outputs = lock(), build_outputs()
    if any(democratic_historical(name, (ROOT / name).read_bytes()) != data for name,data in outputs.items()):
        raise ValueError('commander ledger/runtime mismatch')
    reader = csv.DictReader(io.StringIO(previous.decode('utf-8'), newline=''))
    fields = reader.fieldnames
    if not fields or not {'source_path', 'output_path', 'output_sha256', 'integration_class', 'reason'} <= set(fields):
        raise ValueError('commander ledger schema drift')
    lines, start, seen = previous.splitlines(keepends=True), reader.line_num, set()
    chunks = [b''.join(lines[:start])]
    for row in reader:
        raw, start = b''.join(lines[start:reader.line_num]), reader.line_num
        selected = set(row['output_path'].split(' | ')) & PATHS
        if not selected: chunks.append(raw); continue
        if len(selected) != 1: raise ValueError('ambiguous commander ledger row')
        name = selected.pop()
        record = config['outputs'][name]
        if name in seen or row['source_path'] != name or row['integration_class'] != record['classification']:
            raise ValueError(f'commander ledger ownership drift: {name}')
        seen.add(name)
        suffix = ('; 2026-11-14 selected commander unlock: tools/hok_commander_unlock_lock.json'
                  '; donor=' + config['source_commit'] + '; focus completion or unmarked legacy Super-Korea save'
                  '; previous_output_sha256=' + record['previous_sha256'] + '; original HOK authorship retained')
        old_hash, new_hash = record['previous_sha256'], record['sha256']
        if name == CHARACTERS:
            old_hash, new_hash = name + '=' + old_hash, name + '=' + new_hash
        current = row['output_sha256']
        if new_hash in current and row['reason'].endswith(suffix): chunks.append(raw); continue
        parts = current.split(' | ')
        if parts.count(old_hash) != 1 or suffix in row['reason']:
            raise ValueError(f'commander ledger predecessor drift: {name}')
        parts[parts.index(old_hash)] = new_hash
        row['output_sha256'], row['reason'] = ' | '.join(parts), row['reason'] + suffix
        stream = io.StringIO(newline='')
        newline = '\r\n' if raw.endswith(b'\r\n') else '\n'
        csv.DictWriter(stream, fieldnames=fields, lineterminator=newline).writerow(row)
        chunks.append(stream.getvalue().encode('utf-8'))
    if seen != PATHS: raise ValueError('commander ledger missing reviewed rows')
    return b''.join(chunks)


