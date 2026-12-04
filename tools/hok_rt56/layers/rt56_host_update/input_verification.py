#20261203_kpopmodder: Preserve rt56_host_update input verification in the legacy public namespace.
def verify_inputs() -> None:
    verify_manifest()
    for relative in lock()['files']:
        frozen(relative)
    inventory = json.loads(frozen(lock()['inventory_snapshot']))
    for name, record in inventory.items():
        path = RT56 / name
        if not path.is_file() or sha(path.read_bytes()) != record['sha256']:
            raise ValueError(f'current RT56 host input drift: {name}')
    for name in lock()['removed_paths']:
        if (RT56 / name).exists():
            raise ValueError(f'removed RT56 input reappeared: {name}')
    for group in ('preserved_content_hashes', 'preserved_map_hashes', 'preserved_runtime_hashes'):
        for name, digest in lock()[group].items():
            #20261109_kpopmodder: Prove the exact later repair before comparing every original protected runtime pin.
            from review_followup import historical_bytes as review_historical
            actual = sha(review_historical(name,(ROOT / name).read_bytes()))
            if actual != digest and not (group == 'preserved_content_hashes'
                                         and approved_runtime_revision(name, digest, actual)):
                raise ValueError(f'host adaptation changed protected runtime: {name}')


