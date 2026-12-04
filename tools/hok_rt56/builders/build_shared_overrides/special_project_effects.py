#20261203_kpopmodder: Preserve build_shared_overrides special project effects in the legacy public namespace.
def branch_from_effect(effect_block: str) -> str:
    marker = "\telse_if = { # Hearts of Korea"
    if effect_block.count(marker) != 1:
        raise ValueError("HOK SP effect branch marker changed")
    start = effect_block.index(marker)
    opening = effect_block.index("{", start)
    end = matching_brace(effect_block, opening) + 1
    return effect_block[start:end]


def build_sp_effects() -> bytes:
    host = read_text(VANILLA_ROOT / "common/scripted_effects/SP_scripted_effects.txt")
    donor = read_text(HOK_ROOT / "common/scripted_effects/SP_scripted_effects.txt")
    newline = newline_of(host)
    merged = host
    for effect in KOR_SP_EFFECTS:
        donor_block = one_block(donor, effect)
        korean_branch = normalize_newlines(branch_from_effect(donor_block), newline)

        spans = block_spans(merged, effect, top_level=True)
        if len(spans) != 1:
            raise ValueError(f"vanilla SP effect {effect} changed")
        start, end = spans[0]
        host_block = merged[start:end]
        anchor = "\telse = { #GENERIC"
        if host_block.count(anchor) != 1 or "# Hearts of Korea" in host_block:
            raise ValueError(f"generic insertion point changed in {effect}")
        host_block = host_block.replace(anchor, korean_branch + newline + anchor, 1)
        merged = merged[:start] + host_block + merged[end:]
    if merged.count("else_if = { # Hearts of Korea") != len(KOR_SP_EFFECTS):
        raise ValueError("unexpected number of generated Korean SP branches")
    return merged.encode("utf-8")


