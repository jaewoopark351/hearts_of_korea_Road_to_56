#20261203_kpopmodder: Preserve build_rt56_map strategic regions in the legacy public namespace.
def build_strategic_region() -> bytes:
    data = (RT56_ROOT / "map/strategicregions/186-Korea.txt").read_bytes()
    pattern = re.compile(rb"(provinces\s*=\s*\{)(.*?)(\})", re.DOTALL)
    match = pattern.search(data)
    if not match:
        raise BuildError("could not locate RT56 strategic-region province list")
    existing = [int(value) for value in re.findall(rb"[0-9]+", match.group(2))]
    additions = list(PROVINCE_ID_MAP.values())
    if set(existing) & set(additions):
        raise BuildError("new HOK provinces already occur in RT56 strategic region 186")
    body = match.group(2).rstrip() + b" " + b" ".join(str(value).encode() for value in additions) + b" \r\n\t"
    return data[: match.start(2)] + body + data[match.end(2) :]


