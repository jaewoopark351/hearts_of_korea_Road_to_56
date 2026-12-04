#20261203_kpopmodder: Preserve review_followup output protection in the legacy public namespace.
def preflight_outputs(outputs: dict) -> None:
    #20261114_kpopmodder: Refuse unregistered commander outputs or independent edits before inherited writers.
    from upstream_commanders import preflight_outputs as commander_preflight
    commander_preflight(outputs)
    #20261112_kpopmodder: Reject independent edits to the reviewed recruitment portraits and name outputs before inherited writes.
    from upstream_scientists import preflight_outputs as scientist_preflight
    scientist_preflight(outputs)
    #20261112_kpopmodder: Refuse independent news edits before an older writer can replace them.
    from upstream_capture_news import preflight_outputs as capture_preflight
    capture_preflight(outputs)
    #20261110_kpopmodder: Refuse unregistered industry payloads or independent runtime edits before any older writer runs.
    from upstream_industry_update import preflight_outputs as industry_preflight
    industry_preflight(outputs)
    from english_terminology import preflight_outputs as terminology_preflight, historical_bytes as terminology_historical
    terminology_preflight(outputs)
    root = ROOT.resolve()
    seen = set()
    for relative, data in outputs.items():
        path = (root / relative).resolve()
        name = canonical_name(path.relative_to(root))
        if path in seen:
            raise ValueError(f'duplicate follow-up output: {name}')
        seen.add(path)
        record = lock()['outputs'].get(name)
        if not record:
            continue
        if terminology_historical(name, data) != build_outputs()[name]:
            raise ValueError(f'unreviewed proposed follow-up bytes: {name}')
        if not path.is_file() or sha(terminology_historical(name, path.read_bytes())) not in (record['previous_sha256'], record['sha256']):
            raise ValueError(f'independently changed follow-up runtime: {name}')


