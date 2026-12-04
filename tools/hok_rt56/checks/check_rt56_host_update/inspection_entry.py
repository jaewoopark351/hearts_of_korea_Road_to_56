#20261203_kpopmodder: Preserve check_rt56_host_update inspection entry in the legacy public namespace.
def inspect_payloads(payloads: dict[str, bytes] | None = None, *, root: Path = ROOT,
                     check_live_host: bool = True) -> list[dict]:
    """Inspect disk with optional in-memory relative-path overrides for fixtures."""
    inspector = HostInspector(Path(root), payloads)
    for label, function in (("Korean bookmark/current host preservation", inspector.bookmark),
                            ("generic and dedicated Korean MIO preservation", inspector.mio),
                            ("sea fourteen-state Korean delta", inspector.sea),
                            ("Japanese dated fifteen-state Korean delta", inspector.japan),
                            ("effective logical registration inventory", inspector.logical_ids),
                            ("host adaptation source contracts", inspector.source_contracts)):
        inspector.section(label, function)
    if check_live_host:
        inspector.section("physical current-host inventory", inspector.live_host)
    inspector.results.append({"status": "UNVERIFIED", "check": "current196 host runtime integration",
                              "detail": "Source/AST only; bookmark UI, MIO access, startup modifiers, dated history, effects and saves require separately recorded cold-run evidence."})
    return inspector.results


