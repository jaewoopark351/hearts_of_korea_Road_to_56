#20261203_kpopmodder: Preserve build_integration_manifest host provenance in the legacy public namespace.
def historical_host_bases() -> dict[str, dict[str, str]]:
    lock = prerequisite_update_lock()
    record = lock["previous_manifest"]
    command = ["git", "-c", f"safe.directory={REPO_ROOT.as_posix()}", "-C", str(REPO_ROOT)]
    blob = subprocess.check_output(command + ["rev-parse", f"{lock['compatibility_base_commit']}:{record['path']}"]).decode().strip()
    data = subprocess.check_output(command + ["cat-file", "blob", record["blob"]])
    if blob != record["blob"] or hashlib.sha256(data).hexdigest().upper() != record["object_sha256"]:
        raise RuntimeError("historical RT56 provenance ledger drift")
    return {row["source_path"]: row for row in csv.DictReader(io.StringIO(data.decode("utf-8")))}


def host_base_sha256(relative: str, rule: Rule, output_hash: str, previous: dict) -> str:
    current = sha256(RT56_ROOT / relative)
    prior = previous.get(relative)
    if rule.integration_class == "USE_RT56" or not prior or not prior["rt56_base_sha256"]:
        return current
    historical = prior["rt56_base_sha256"]
    if current == historical:
        return current
    if output_hash != prior["output_sha256"]:
        raise RuntimeError(f"changed output requires a reviewed RT56 rebase: {relative}")
    return historical


#20261012_kpopmodder: Reverse only the reviewed civic overlays when auditing historical ledger layers.
def historical_civic_bytes(relative: str, data: bytes) -> bytes:
    return remove_civic_update(relative, data) if relative in CIVIC_UPDATE_MODIFIED_PATHS else data


