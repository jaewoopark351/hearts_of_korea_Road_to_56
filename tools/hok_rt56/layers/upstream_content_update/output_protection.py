#20261203_kpopmodder: Preserve upstream_content_update output protection in the legacy public namespace.
def preflight_outputs(outputs: dict) -> None:
    """Reject unsafe destinations or independent edits before any writer runs.

    Older generators retain their established behavior for unrelated files.
    Content-owned files may only advance from their exact recorded ancestor
    or an explicitly reviewed earlier output revision (or remain final).
    Newly added files must be absent or an explicitly known output.
    """
    root = ROOT.resolve()
    records = lock().get('outputs', {}) if LOCK_PATH.exists() else {}
    # Windows resolves case variants to the same physical target; they must
    # not bypass a content-owned path's recorded-hash protection.
    records_by_name = {name.casefold(): record for name, record in records.items()}
    errors = []
    seen = set()
    for relative, data in outputs.items():
        destination = (root / Path(relative)).resolve()
        try:
            name = destination.relative_to(root).as_posix()
        except ValueError:
            errors.append(f'November output escapes repository: {destination}')
            continue
        if destination in seen:
            errors.append(f'November duplicate output destination: {name}')
            continue
        seen.add(destination)
        record = records_by_name.get(name.casefold())
        if not record:
            continue
        #20261109_kpopmodder: Admit only exact review-final bytes after proving their unchanged November ancestor.
        from review_followup import historical_bytes as review_historical
        if sha(review_historical(name,data)) != record['sha256']:
            errors.append(f'refusing unreviewed November output bytes: {name}')
            continue
        if destination.exists() and not destination.is_file():
            errors.append(f'November output is not a regular file: {name}')
            continue
        current = destination.read_bytes() if destination.is_file() else None
        digest = sha(review_historical(name,current)) if current is not None else None
        #20261109_kpopmodder: Accept only recorded prior generated revisions when advancing a reviewed parser or display repair.
        accepted={record['sha256'],record.get('previous_sha256'),*record.get('accepted_previous_outputs',[])}
        if digest not in accepted:
            errors.append(f'refusing independently changed runtime: {name}')
    if errors:
        raise ValueError('\n'.join(errors))
    from review_followup import preflight_outputs as review_preflight
    review_preflight(outputs)
    #20261108_kpopmodder: Protect the separate current-host outputs in every existing writer as well.
    from rt56_host_update import preflight_outputs as host_preflight
    host_preflight(outputs)


