#20261203_kpopmodder: Preserve korean_second_wave_geography input contracts in the legacy public namespace.
def verify_geography_inputs() -> None:
    """Validate the evidence pins without changing the sources or production tree."""
    for key, expected in GEOGRAPHY_HASHES.items():
        root, relative = key.split("/", 1)
        source = ROOTS[root] / relative
        actual = hashlib.sha256(source.read_bytes()).hexdigest().upper()
        if actual != expected:
            raise ValueError(f"ADR-0005 source drift: {source}: expected {expected}, got {actual}")
    # These regions are inherited from vanilla, not from donor state overrides.
    for state_id in STRONGHOLD_GROUPS:
        for path in (ROOTS["donor"] / "history/states").glob("*.txt"):
            text = re.sub(r"#[^\n]*", "", path.read_text(encoding="utf-8-sig"))
            if re.search(rf"\bid\s*=\s*{state_id}\b", text):
                raise ValueError(f"new donor override invalidates ADR-0005: {path}")
    source_provinces = {}
    target_provinces = {}
    for key in GEOGRAPHY_HASHES:
        if "/history/states/" not in key:
            continue
        root, relative = key.split("/", 1)
        state_id = int(Path(relative).name.split("-", 1)[0])
        (source_provinces if root == "vanilla" else target_provinces)[state_id] = _state_provinces(ROOTS[root] / relative)
    for source, group in STRONGHOLD_GROUPS.items():
        for target in group:
            overlaps = {candidate: len(provinces & target_provinces[target]) for candidate, provinces in source_provinces.items()}
            winners = [candidate for candidate, count in overlaps.items() if count == max(overlaps.values())]
            if winners != [source]:
                raise ValueError(f"ADR-0005 dominant-province decision no longer holds for {target}: {overlaps}")


