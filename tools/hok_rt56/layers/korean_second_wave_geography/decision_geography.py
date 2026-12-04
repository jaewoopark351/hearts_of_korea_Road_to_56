#20261203_kpopmodder: Preserve korean_second_wave_geography decision geography in the legacy public namespace.
def _transform_decisions(text: str) -> str:
    text = _expand_state_scopes(text, {328: 20, 714: 5, 717: 5})
    for source, count in ((328, 4), (714, 1), (717, 1)):
        pattern = rf"\bstate = {source}\b"
        if len(re.findall(pattern, text)) != count:
            raise ValueError(f"unexpected map highlight coverage for {source}")
        text = re.sub(pattern, " ".join(f"state = {target}" for target in STATE_GROUPS[source]), text)
    return text


