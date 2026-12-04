#20261203_kpopmodder: Preserve rt56_host_update output protection in the legacy public namespace.
def preflight_outputs(outputs: dict) -> None:
    if not LOCK_PATH.is_file():
        return
    indexed = {name.casefold(): r for name, r in lock()['outputs'].items()}
    touched = False
    for name, data in outputs.items():
        path = (ROOT / name).resolve()
        relative = path.relative_to(ROOT.resolve()).as_posix()
        record = indexed.get(relative.casefold())
        if not record:
            continue
        touched = True
        if sha(data) != record['sha256']:
            raise ValueError(f'unreviewed proposed host output: {relative}')
        if not path.is_file() or sha(path.read_bytes()) not in {record['previous_sha256'], record['sha256']}:
            raise ValueError(f'independently edited host output: {relative}')
    if touched:
        verify_inputs()


