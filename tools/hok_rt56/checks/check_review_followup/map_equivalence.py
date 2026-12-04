#20261203_kpopmodder: Preserve check_review_followup map equivalence in the legacy public namespace.
def _check_map(before: bytes, after: bytes) -> None:
    _require(before.count(MAP_ROW) == 1 and before.count(b"1153;floating_harbor;") == 1,
             "follow-up map ancestor does not contain the unique reviewed placement")
    _require(b"1153;floating_harbor;" not in after,
             "follow-up map retains or replaces the inland placement")
    _require(before.replace(MAP_ROW, b"", 1) == after,
             "follow-up map changed rows or bytes beyond the one reviewed removal")


