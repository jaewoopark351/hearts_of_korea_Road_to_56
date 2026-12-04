#20261203_kpopmodder: Preserve upstream_state_references owner additions in the legacy public namespace.
def reference_additions(donor_root: Path) -> dict[str, bytes]:
    """Return two same-path full-host merges, avoiding duplicate global IDs."""
    _donor(donor_root, "common/scripted_effects/00_HOK_KOR_state_reference_effects.txt")
    _donor(donor_root, "common/script_constants/zzzz_HOK_KOR_state_reference_constants.txt")
    soviet = "common/scripted_effects/SOV_scripted_effects.txt"
    constants = "common/script_constants/state_groups.txt"
    return {soviet: _soviet_effect(_host(donor_root, soviet)), constants: _border_constants(_host(donor_root, constants))}
