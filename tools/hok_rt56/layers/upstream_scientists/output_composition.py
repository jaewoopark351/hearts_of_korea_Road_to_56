#20261203_kpopmodder: Preserve upstream_scientists output composition in the legacy public namespace.
@lru_cache(maxsize=1)
def build_outputs() -> dict[str, bytes]:
    sources = manifest()["sources"]
    outputs = {}
    for name in sorted(SCIENTIST_PATHS):
        source_name = NAMES_SOURCE if name == NAMES else name
        record = sources[source_name]
        data = frozen(record["snapshot"], record["sha256"], record["size"])
        outputs[name] = apply_name_exclusions() if name == NAMES else data
    verify_portraits(outputs[PORTRAITS])
    for name, record in operative_manifest()["sources"].items():
        outputs[name] = frozen(record["snapshot"], record["sha256"], record["size"], root=OPERATIVE_SNAPSHOT)
    verify_portraits(outputs[PORTRAITS], role="operative")
    for name, data in outputs.items():
        expected = lock()["outputs"][name]
        if sha(data) != expected["sha256"] or len(data) != expected["size"]:
            raise ValueError(f"recruitment generated output drift: {name}")
    verify_assets(outputs)
    verify_collisions()
    return outputs


