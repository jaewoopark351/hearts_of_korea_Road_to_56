#20261203_kpopmodder: Preserve upstream_civic_display owner additions in the legacy public namespace.
def civic_additions(donor_root: Path) -> dict[str, bytes]:
    """The display delta adds keys to existing files, never new runtime paths."""
    return {}
