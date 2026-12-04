#20261203_kpopmodder: Preserve korean_state_split_content owner additions in the legacy public namespace.
def additions(*, read_after=None) -> dict[str, bytes]:
    """Return the two frozen HOK-specific state-name files, without writing."""
    if read_after is None:
        from korean_state_split import read_after
    outputs = {}
    for relative in _LOCALE_PATHS:
        source = read_after(relative)
        text = _text(source)
        rows = {m.group(2): m.group(3) for m in _ROW.finditer(text)}
        if rows != {key: names[0] for key, names in _ENGLISH_NAMES.items()}:
            raise ValueError(f"unreviewed state-split localisation: {relative}")
        if relative.startswith("localisation/english/"):
            text = _ROW.sub(lambda m: m.group(1) + _ENGLISH_NAMES[m.group(2)][1] + m.group(4), text)
        outputs[relative] = _encode(text, source)
    return outputs


#20261107_kpopmodder: Keep exact facility-location tooltips aligned with the two successor states used by the port.
_RESEARCH_LOCALE_PATHS = (
    "localisation/english/HOK_KOR_research_network_l_english.yml",
    "localisation/korean/HOK_KOR_research_network_l_korean.yml",
)
_RESEARCH_LOCALE_NOTE = (
    "#20261107_kpopmodder: Name the exact successor state preferred by each research facility.\n"
)
_RESEARCH_LOCALE_EDITS = {
    "HOK_KOR_naval_research_network_tt": ("$STATE_920$", "$HOK_KOR_STATE_1086$"),
    "HOK_KOR_nuclear_research_network_tt": ("$STATE_918$", "$HOK_KOR_STATE_1028$"),
}


