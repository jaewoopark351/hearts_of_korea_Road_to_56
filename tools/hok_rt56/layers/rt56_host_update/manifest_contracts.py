#20261203_kpopmodder: Preserve rt56_host_update manifest contracts in the legacy public namespace.
def current_manifests() -> list[str]:
    acf = (RT56.parents[2] / 'appworkshop_394360.acf').read_text(encoding='utf-8-sig')
    entries = re.findall(r'"820260968"\s*\{([^{}]+)\}', acf)
    return [m for entry in entries for m in re.findall(r'"(?:latest_)?manifest"\s*"(\d+)"', entry)]


def verify_manifest() -> None:
    entries = current_manifests()
    if len(entries) < 2 or any(m != lock()['workshop_manifest'] for m in entries):
        raise ValueError('RT56 transition installed/latest manifest drift')


def approved_manifest_transition(previous: str, actual: list[str]) -> bool:
    if not LOCK_PATH.is_file():
        return False
    return (previous == lock()['previous_manifest'] and len(actual) >= 2
            and all(m == lock()['workshop_manifest'] for m in actual))


def approved_input_transition(provider: str, relative: str, previous: str, actual: str) -> bool:
    if not LOCK_PATH.is_file():
        return False
    record = lock()['legacy_bridge'].get(provider.upper() + '/' + relative)
    if not record or record['previous_sha256'] != previous or record['sha256'] != actual:
        return False
    verify_manifest()
    return True


def approved_runtime_revision(relative: str, previous: str, actual: str) -> bool:
    """Accept only the reviewed recovery display revision over its old host-preservation pin."""
    #20261109_kpopmodder: Preserve the original32 hashes and bridge only the two recovery wrappers explicitly approved later.
    revisions = lock().get('approved_runtime_revisions', {})
    if set(revisions) != {CIVIC} or relative != CIVIC:
        return False
    record = revisions[CIVIC]
    if (record.get('previous_sha256') != previous or record.get('sha256') != actual
            or record.get('event_ids') != [3, 13]
            or record.get('source_lock') != 'tools/hok_upstream_content_lock.json'):
        return False
    source = json.loads((ROOT / record['source_lock']).read_text(encoding='utf-8'))
    output = source['outputs'][relative]
    revisions = [item for item in output.get('revision_history', [])
                 if item.get('sha256') == previous and item.get('snapshot_path') == record.get('previous_snapshot')]
    return (source.get('civic_recovery_event_wrappers') == [3, 13]
            and output['sha256'] == actual and previous in output.get('accepted_previous_outputs', [])
            and len(revisions) == 1
            and sha((ROOT / 'docs/upstream/hok-content-update-20261108' / record['previous_snapshot']).read_bytes()) == previous)


