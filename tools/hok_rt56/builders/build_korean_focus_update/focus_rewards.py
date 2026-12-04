#20261203_kpopmodder: Preserve build_korean_focus_update focus rewards in the legacy public namespace.
def add_port_note(data: bytes, note: str) -> bytes:
    """Add the migration note while preserving the source BOM and line ends."""
    bom = b"\xef\xbb\xbf" if data.startswith(b"\xef\xbb\xbf") else b""
    payload = data[len(bom):]
    newline = b"\r\n" if b"\r\n" in payload else b"\n"
    return bom + note.encode("utf-8") + newline + payload


def add_independent_party_reward(data: bytes) -> bytes:
    # [2026-09-22]_kpopmodder: Port only the reviewed reward from donor 698b6eb, retaining the pinned tree.
    newline = b"\r\n" if b"\r\n" in data else b"\n"
    start = b"\tfocus = {" + newline + b"\t\tid = KOR_independent_party_in_power" + newline
    if data.count(start) != 1:
        raise ValueError("expected one independent-party focus")
    offset = data.index(start)
    end = data.index(newline + b"\t}" + newline, offset) + len(newline + b"\t}")
    focus = data[offset:end]
    tail = newline + b"\t\t}" + newline + b"\t}"
    if not focus.endswith(tail) or b"partial_economic_mobilisation" in focus:
        raise ValueError("independent-party reward no longer matches the reviewed source")
    reward = newline.join((
        b"",
        b"",
        b"\t\t\t# [2026-09-22]_kpopmodder: Grant partial mobilization without downgrading higher economy laws.",
        b"\t\t\tif = {",
        b"\t\t\t\tlimit = {",
        b"\t\t\t\t\tOR = {",
        b"\t\t\t\t\t\thas_idea = civilian_economy",
        b"\t\t\t\t\t\thas_idea = low_economic_mobilisation",
        b"\t\t\t\t\t}",
        b"\t\t\t\t}",
        b"\t\t\t\tadd_ideas = partial_economic_mobilisation",
        b"\t\t\t}",
    ))
    return data[:offset] + focus[:-len(tail)] + reward + tail + data[end:]


