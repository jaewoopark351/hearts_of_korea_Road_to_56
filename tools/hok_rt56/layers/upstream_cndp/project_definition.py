#20261203_kpopmodder: Preserve upstream_cndp project definition in the legacy public namespace.
def _source_project(text: str, region: str, state: int, provinces: tuple[int, ...]) -> str:
    key = "HOK_KOR_cndp_develop_" + region
    block = _one(text, key)
    start = text.rfind("\n", 0, block.start) + 1
    preceding = text.rfind("\n", 0, max(0, start - 1)) + 1
    if text[preceding:start].lstrip().startswith("#20261108_kpopmodder: Develop state "):
        start = preceding
    result = text[start:block.end]
    expected = {"cost": "150" if region == "gangwon" else "75",
                "days_remove": "180" if region == "gangwon" else "90",
                "civilian_factory_use": "5", "fire_only_once": "no",
                "tag": "KOR", "state": str(state)}
    if any(_values(result, name) != [value] for name, value in expected.items()):
        raise ValueError(f"unreviewed donor CNDP project contract: {region}")
    if tuple(map(int, _values(result, "province"))) != provinces:
        raise ValueError(f"unreviewed donor CNDP victory points: {region}")
    if _values(result, "set_state_flag") != [SUCCESS_FLAG]:
        raise ValueError(f"unreviewed donor CNDP completion flag: {region}")
    if any(name in _values(result, "type") for name in ("industrial_complex", "arms_factory", "dockyard")):
        raise ValueError(f"unexpected direct CNDP factory reward: {region}")
    return result


