#20261203_kpopmodder: Preserve korean_state_split_shared host inputs in the legacy public namespace.
def current_shared_inputs(*, frozen_inputs: Mapping[str, bytes] | None = None) -> dict[str, bytes]:
    """Build current physical host inputs in memory; caller must pin every input.

    Historical verification remains unchanged and is deliberately not called by
    this new reviewed-current-host path.  The central split lock validates these
    physical inputs before/after generation instead.
    """
    import build_east_asia_overrides as east
    import build_shared_overrides as shared

    if frozen_inputs is not None:
        if set(frozen_inputs) != set(FROZEN_755_INTERMEDIATE_SHA256):
            raise SplitSharedError("historical shared intermediate allowlist changed")
        for name, data in frozen_inputs.items():
            if hashlib.sha256(data).hexdigest().upper() != FROZEN_755_INTERMEDIATE_SHA256[name]:
                raise SplitSharedError(f"historical shared intermediate drift: {name}")

    builders = {
        "common/scripted_triggers/JAP_scripted_triggers.txt": east.build_jap_scripted_triggers,
        "events/WTT_Japan.txt": east.build_wtt_japan,
        "events/SEA_Japan.txt": east.build_sea_japan,
        "common/decisions/JAP.txt": east.build_jap_decisions,
        "common/national_focus/china_shared_TSR.txt": east.build_china_shared,
        "common/on_actions/14_sea_on_actions.txt": east.build_on_actions,
        "events/WTT_PRC.txt": east.build_wtt_prc,
        "events/r56_japan.txt": east.build_r56_japan,
        "history/countries/JAP - Japan.txt": east.build_jap_history,
        "common/peace_conference/ai_peace/USA.txt": east.build_usa_peace_ai,
    }
    outputs = {name: frozen_inputs[name] if frozen_inputs is not None and name in frozen_inputs
               else east.encode_text(*builder()) for name, builder in builders.items()}
    outputs["common/decisions/KOR.txt"] = shared.build_kor_decisions()
    outputs["common/national_focus/japan.txt"] = (east.RT56_ROOT / "common/national_focus/japan.txt").read_bytes()
    path = east.VANILLA_ROOT / "common/peace_conference/ai_peace/SOV.txt"
    text, fmt = east.read_text(path)
    nodes = parse(text)
    edits = []
    for key, mapping in (("SOV_puppet_n_korea", {527: (527, 917), 1028: (918,)}),
                         ("SOV_not_puppet_s_korea", {1029: (1144,), 1031: (1145, 919, 1146), 1030: (920,)})):
        block = _named(nodes, key)
        found = {int(n.value) for n in walk(block.children) if n.key == "state" and n.value.isdigit()}
        if not mapping.keys() <= found:
            raise SplitSharedError(f"current SOV host Korean membership changed: {key}")
        for node in walk(block.children):
            if node.key == "state" and node.value.isdigit() and int(node.value) in mapping:
                ids = mapping[int(node.value)]
                replacement = "OR = { " + " ".join(f"state = {state}" for state in ids) + " }"
                edits.append((node.start, node.end, replacement))
    outputs["common/peace_conference/ai_peace/SOV.txt"] = east.encode_text(_splice(text, edits), fmt)
    if set(outputs) != SHARED_PATHS:
        raise SplitSharedError("current shared input allowlist mismatch")
    return outputs
