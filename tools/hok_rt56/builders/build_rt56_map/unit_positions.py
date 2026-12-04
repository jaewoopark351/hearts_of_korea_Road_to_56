#20261203_kpopmodder: Preserve build_rt56_map unit positions in the legacy public namespace.
def build_unitstacks() -> bytes:
    rt_data = (RT56_ROOT / "map/unitstacks.txt").read_bytes()
    rt_lines = normalized_nonempty_lines(rt_data)
    donor_lines = normalized_nonempty_lines((HOK_ROOT / "map/unitstacks.txt").read_bytes())
    additions = [line for line in donor_lines if first_semicolon_id(line) in PROVINCE_ID_MAP]
    if len(additions) != 536:
        raise BuildError(f"expected 536 HOK unit-stack rows, found {len(additions)}")
    rewritten = []
    for line in additions:
        old_id, remainder = line.split(b";", 1)
        rewritten.append(str(PROVINCE_ID_MAP[int(old_id)]).encode() + b";" + remainder)
    merged = rt_lines + rewritten
    pairs = [(int(line.split(b";", 2)[1]), int(line.split(b";", 1)[0])) for line in merged]
    if len(pairs) != len(set(pairs)):
        raise BuildError("duplicate (zoom, province) pair in merged unit-stack rows")
    merged.sort(key=lambda line: (int(line.split(b";", 2)[1]), int(line.split(b";", 1)[0])))
    return join_rt_lines(merged, final_newline=True)


