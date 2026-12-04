#20261203_kpopmodder: Preserve upstream_scientists operative sources in the legacy public namespace.
@lru_cache(maxsize=1)
def operative_manifest() -> dict:
    config = lock()["operative_update"]
    result = json.loads(frozen("source-manifest.json", config["source_manifest_sha256"], root=OPERATIVE_SNAPSHOT))
    documents = {"AGENTS.md", "docs/HOK_KOREAN_OPERATIVE_PORTRAIT_PLAN.md",
                 "docs/data/HOK_KOREAN_OPERATIVE_PORTRAIT_ASSET_MANIFEST.json",
                 "docs/incidents/2026-11-12-korean-operative-portraits.md",
                 "docs/incidents/2026-11-12-korean-operative-outfit-background.md"}
    references = {
        "RT56/descriptor.mod", "RT56/portraits/00_portraits.txt", "RT56/portraits/r56_portraits.txt",
        "RT56/portraits/02_tiger_portraits.txt", "RT56/portraits/00_portraits_operatives.txt",
        "RT56/common/decisions/lar_agent_recruitment_decisions.txt", "VANILLA/launcher-settings.json",
        "VANILLA/dlc/dlc028_la_resistance/portraits/027_lar_portraits.txt",
        "VANILLA/dlc/dlc028_la_resistance/interface/lar_portraits.gfx",
        "VANILLA/documentation/effects_documentation.md",
        "VANILLA/common/decisions/lar_agent_recruitment_decisions.txt",
        "VANILLA/gfx/interface/naval_leader_selection_entry_bg.dds",
        "COMPAT/history/countries/KOR - Korea.txt", "COMPAT/interface/leader_portraits_HoK.gfx",
        "COMPAT/gfx/leaders/KOR/portrait_KOR_operative_Bonggil_Yoon.dds",
        "COMPAT/gfx/leaders/KOR/portrait_KOR_operative_Bongchang_Lee.dds",
    }
    prior = result.get("prior_scientist_contract", {})
    if (result.get("schema_version") != 1 or result.get("source_commit") != config["source_commit"]
            or result.get("compatibility_baseline", {}).get("commit") != config["compatibility_base_commit"]
            or set(result.get("sources", {})) != OPERATIVE_ADDITIONS | {PORTRAITS}
            or set(result.get("documents", {})) != documents
            or set(result.get("references", {})) != references
            or set(result.get("predecessors", {})) != {PORTRAITS}
            or prior.get("lock_sha256") != config["previous_lock_sha256"]
            or prior.get("revision") != "2026-11-12-scientists-v2"
            or set(prior.get("outputs", {})) != SCIENTIST_PATHS):
        raise ValueError("operative snapshot inventory or previous ownership drift")
    for group, prefix in (("sources", "source/"), ("documents", "documents/"), ("predecessors", "compat_before/")):
        for name, record in result[group].items():
            if record["snapshot"] != prefix + name:
                raise ValueError(f"operative snapshot path drift: {name}")
            frozen(record["snapshot"], record["sha256"], record["size"], root=OPERATIVE_SNAPSHOT)
    previous = result["predecessors"][PORTRAITS]
    if previous["sha256"] != config["previous_portrait_sha256"] or previous["size"] != config["previous_portrait_size"]:
        raise ValueError("operative snapshot lost the exact scientist portrait predecessor")
    for name, record in prior["outputs"].items():
        expected = previous if name == PORTRAITS else lock()["outputs"][name]
        if record["sha256"] != expected["sha256"] or record["size"] != expected["size"]:
            raise ValueError(f"operative update changed a historical scientist or name output pin: {name}")
    roots = {"RT56": Path(lock()["rt56_root"]), "VANILLA": Path(lock()["vanilla_root"]), "COMPAT": ROOT}
    for name, record in result["references"].items():
        provider, relative = name.split("/", 1)
        root = roots[provider].resolve()
        path = (root / relative).resolve()
        path.relative_to(root)
        data = path.read_bytes()
        #20261114_kpopmodder: Keep fixed-operative history pins after proving the separate commander-only history delta.
        if provider == "COMPAT":
            from upstream_commanders import historical_bytes as commander_historical
            data = commander_historical(relative, data)
        if (Path(record["source_path"]).resolve() != path or sha(data) != record["sha256"]
                or len(data) != record["size"]):
            raise ValueError(f"operative fixed-content or installed reference drift: {name}")
    return result


