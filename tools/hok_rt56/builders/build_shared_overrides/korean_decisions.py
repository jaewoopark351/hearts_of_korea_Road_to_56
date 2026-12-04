#20261203_kpopmodder: Preserve build_shared_overrides korean decisions in the legacy public namespace.
def build_kor_decisions() -> bytes:
    """Rebase the Korean core-state target list on current vanilla."""
    host = read_text(VANILLA_ROOT / "common/decisions/KOR.txt")
    newline = newline_of(host)
    old = newline.join(
        (
            "\t\t\t\t\tstate = 525",
            "\t\t\t\t\tstate = 1031",
            "\t\t\t\t\tstate = 1030",
            "\t\t\t\t\tstate = 1029",
            "\t\t\t\t\tstate = 1028",
            "\t\t\t\t\tstate = 527",
        )
    )
    new = newline.join(
        (
            "\t\t\t\t\tstate = 525",
            "\t\t\t\t\tstate = 1145",
            "\t\t\t\t\tstate = 920",
            "\t\t\t\t\tstate = 1144",
            "\t\t\t\t\tstate = 918",
            "\t\t\t\t\tstate = 527",
            "\t\t\t\t\tstate = 919 # HoK: Jeolla",
            "\t\t\t\t\tstate = 917 # HoK: Hwanghae",
            "\t\t\t\t\tstate = 1146 # HoK: Jeju",
        )
    )
    if host.count(old) != 1:
        raise ValueError("vanilla KOR core-state decision list changed")
    merged = host.replace(old, new, 1)
    if any(f"state = {identifier}" in merged for identifier in (1028, 1029, 1030, 1031)):
        raise ValueError("legacy HOK state remains in generated vanilla KOR decisions")
    return merged.encode("utf-8")


