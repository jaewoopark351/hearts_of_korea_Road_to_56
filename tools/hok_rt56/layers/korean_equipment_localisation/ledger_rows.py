#20261203_kpopmodder: Preserve korean_equipment_localisation ledger rows in the legacy public namespace.
def _ledger_parts(data: bytes) -> tuple[bytes, list[str], list[dict], list[bytes]]:
    reader = csv.DictReader(io.StringIO(data.decode('utf-8'), newline=''))
    fields = reader.fieldnames
    if not fields or not {'source_path', 'output_path', 'integration_class', 'reason', 'output_sha256'}.issubset(fields):
        raise ValueError('equipment ledger schema drift')
    lines = data.splitlines(keepends=True)
    start = reader.line_num
    header = b''.join(lines[:start])
    rows, chunks = [], []
    for row in reader:
        rows.append(row)
        chunks.append(b''.join(lines[start:reader.line_num]))
        start = reader.line_num
    return header, fields, rows, chunks


def _ledger_row(row: dict, fields: list[str]) -> bytes:
    stream = io.StringIO(newline='')
    csv.DictWriter(stream, fieldnames=fields, lineterminator='\n').writerow(row)
    return stream.getvalue().encode('utf-8')


#20261110_kpopmodder: Preserve the immutable 1541-row ledger while projecting only the two approved descriptor cells.
def preview_descriptor_ledger_base() -> bytes:
    before = frozen('ledger_before.csv', lock()['ledger_before_sha256'])
    header, fields, rows, chunks = _ledger_parts(before)
    matches = [i for i, row in enumerate(rows) if row['source_path'] == DESCRIPTOR]
    if len(rows) != 1541 or len(matches) != 1:
        raise ValueError('equipment descriptor ledger identity drift')
    index = matches[0]
    old = rows[index]
    if (old['output_path'] != DESCRIPTOR or old['integration_class'] != 'OVERRIDE'
            or old['status'] != 'SHIPPED' or old['output_sha256'] != sha(descriptor_before())):
        raise ValueError('equipment descriptor ledger ancestor drift')
    updated = dict(old)
    updated['output_sha256'] = sha(descriptor_bytes())
    updated['reason'] += ('; 2026-11-10 equipment localisation ordering edge: tools/hok_equipment_localisation_lock.json; '
                          'previous_output_sha256=' + sha(descriptor_before()) + '; '
                          'added_dependency=The Road to 56 Korean Translation; existing dependencies, identity and other descriptor fields retained')
    if {field for field in fields if old[field] != updated[field]} != {'output_sha256', 'reason'}:
        raise ValueError('equipment descriptor ledger projection changed an unapproved field')
    chunks[index] = _ledger_row(updated, fields)
    return header + b''.join(chunks)


def descriptor_ledger_base() -> bytes:
    data = preview_descriptor_ledger_base()
    if sha(data) != lock()['descriptor_projected_ledger_sha256']:
        raise ValueError('equipment registered descriptor ledger projection drift')
    return data


def _locale_ledger_rows(fields: list[str]) -> bytes:
    config = lock()
    outputs = build_outputs()
    stream = io.StringIO(newline='')
    writer = csv.DictWriter(stream, fieldnames=fields, lineterminator='\n')
    for locale in LOCALES:
        relative = output_path(locale)
        original = config['originals'][locale]
        classification = config['outputs'][relative]['classification']
        row = {field: '' for field in fields}
        row.update(source_path=relative, output_path=relative, integration_class=classification,
                   status='GENERATED' if classification == 'THREE_WAY_MERGE' else 'SHIPPED',
                   exact_path_rt56_collision='no', output_sha256=sha(outputs[relative]),
                   reason=('2026-11-10 HOK equipment localisation; generator=tools/korean_equipment_localisation.py; '
                           'lock=tools/hok_equipment_localisation_lock.json; '
                           f'preserved_compat_source={original_path(locale)}; preserved_source_sha256={original["sha256"]}; '
                           '13 inherited HOK names and four compatibility-authored 1949/1953 names; '
                           'logical KOR overrides only; original HOK and translation authorship retained; '
                           'source capsule=docs/upstream/hok-equipment-localisation-20261110'))
        if locale == 'korean':
            row['reason'] += ('; exact translation-provider path merge; host_provider=RT56 Korean Translation; '
                              'host_base_sha256=' + config['korean_host_merge']['sha256'] + '; '
                              '1308 host keys retained, only 17 KOR values replaced, 1291 non-KOR values and raw bytes retained; '
                              'selected Korean configuration requires RTK; Korean without RTK is outside the preservation claim; '
                              'translation contributors retain authorship; public redistribution permission not established by this local merge; '
                              'v6 restores the exact v4 Korean payload after narrow v5 KO06 UI failure; '
                              'the registered descriptor retains the RTK dependency sufficient for KO05 nine-observable control')
        writer.writerow(row)
    return stream.getvalue().encode('utf-8')


def ledger_bytes(previous: bytes) -> bytes:
    """Project one descriptor row and append two exact localisation rows; reject all other changes."""
    config = lock()
    for relative, data in build_outputs().items():
        if (ROOT / relative).read_bytes() != data:
            raise ValueError(f'equipment ledger runtime mismatch: {relative}')
    old_base = frozen('ledger_before.csv', config['ledger_before_sha256'])
    new_base = descriptor_ledger_base()
    header, fields, rows, chunks = _ledger_parts(previous)
    if fields != _ledger_parts(old_base)[1]:
        raise ValueError('equipment ledger field inventory drift')
    # Descriptor is an existing row, not part of the two-row localisation tail.
    task_names = {output_path(locale) for locale in LOCALES} | config['superseded_outputs'].keys()
    first = next((i for i, row in enumerate(rows) if row['output_path'] in task_names), None)
    base = previous if first is None else header + b''.join(chunks[:first])
    if base not in (old_base, new_base):
        raise ValueError('equipment ledger base differs outside the exact descriptor projection')
    expected = new_base + _locale_ledger_rows(fields)
    if previous == expected:
        return previous
    if first is not None and sha(previous) not in config['accepted_previous_ledger_sha256']:
        raise ValueError('equipment existing task rows differ from registered migration')
    return expected


