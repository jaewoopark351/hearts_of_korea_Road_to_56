#20261203_kpopmodder: Preserve upstream_state_references transform entry in the legacy public namespace.
def apply_references(relative: str, base: bytes, donor_root: Path) -> bytes:
    """Transform only reviewed reference consumers; leave other bytes intact."""
    if relative not in {
        "common/decisions/KOR_decision.txt", "common/national_focus/korea.txt",
        "common/national_focus/japan.txt", "events/korea.txt",
        "history/countries/KCH - Korean China.txt",
    }:
        return base
    _donor(donor_root, relative)
    text, bom = _decode(base)
    if relative == "common/decisions/KOR_decision.txt":
        text = _decision_references(text)
    elif relative == "common/national_focus/korea.txt":
        text = _korean_focus_references(text)
    elif relative == "common/national_focus/japan.txt":
        text = _japanese_korean_fort(text)
    elif relative == "events/korea.txt":
        text = _event_references(text)
    else:
        text = _replace_once(text, "capital = 613 # Nanjing",
            "#20261108_kpopmodder: Keep the intended Nanjing capital at its actual RT56 state parent."
            + _newline(text) + "capital = 1114 # Nanjing", "KCH Nanjing capital")
    return bom + text.encode("utf-8")


