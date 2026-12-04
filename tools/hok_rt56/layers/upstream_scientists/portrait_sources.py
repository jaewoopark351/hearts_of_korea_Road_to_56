#20261203_kpopmodder: Preserve upstream_scientists portrait sources in the legacy public namespace.
def scientist_portraits() -> bytes:
    record = manifest()["sources"][PORTRAITS]
    result = frozen(record["snapshot"], record["sha256"], record["size"])
    config = lock()["operative_update"]
    if sha(result) != config["previous_portrait_sha256"] or len(result) != config["previous_portrait_size"]:
        raise ValueError("operative update changed the original scientist portrait input")
    verify_portraits(result)
    return result


