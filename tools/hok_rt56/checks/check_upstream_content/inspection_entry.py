#20261203_kpopmodder: Preserve check_upstream_content inspection entry in the legacy public namespace.
def inspect_payloads(payloads: dict[str, bytes] | None = None, *, root: Path = ROOT) -> list[dict]:
    """Inspect physical files with optional relative-path byte overrides for fixtures."""
    inspector = Inspector(Path(root), payloads)
    for label, function in (("CNDP source contracts", inspector.cndp), ("civic display source contracts", inspector.civic),
                            ("localisation source contracts", inspector.locales), ("foreign host preservation", inspector.host),
                            ("frozen source and preserved map hashes", inspector.integrity),
                            ("effective global registration inventory", inspector.global_registrations)):
        inspector.section(label, function)
    return inspector.results


