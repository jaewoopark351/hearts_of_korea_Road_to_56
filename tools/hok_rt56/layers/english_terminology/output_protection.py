#20261203_kpopmodder: Preserve english_terminology output protection in the legacy public namespace.
def preflight_outputs(outputs: dict) -> None:
    #20261120_kpopmodder: Check exact historical English bytes beneath the separately guarded democratic successor.
    from upstream_democratic_support import historical_bytes as democratic_historical
    root, seen = ROOT.resolve(), set()
    for relative, data in outputs.items():
        path = (root / relative).resolve()
        name = canonical_name(path.relative_to(root))
        if path in seen:
            raise ValueError(f'duplicate English terminology output: {name}')
        seen.add(path)
        record = lock()['outputs'].get(name)
        if record is None:
            continue
        if democratic_historical(name, data) != build_outputs()[name]:
            raise ValueError(f'unreviewed proposed English terminology bytes: {name}')
        if not path.is_file() or sha(democratic_historical(name, path.read_bytes())) not in (record['previous_sha256'], record['sha256']):
            raise ValueError(f'independently changed English terminology runtime: {name}')


