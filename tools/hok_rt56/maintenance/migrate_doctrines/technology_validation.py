#20261203_kpopmodder: Preserve migrate_doctrines technology validation in the legacy public namespace.
def assert_no_legacy_doctrine_tech(text: str, label: Path) -> None:
    assignment = re.compile(
        r"(?m)^[ \t]*(" + "|".join(sorted(LEGACY_TECH_IDS)) + r")[ \t]*=[ \t]*1(?:[ \t]*#.*)?$"
    )
    for block in set_technology_blocks(text):
        match = assignment.search(block)
        if match:
            raise ValueError(
                f"{label}: legacy doctrine {match.group(1)!r} remains in set_technology"
            )


def assert_no_retired_transport_tech(text: str, label: Path) -> None:
    assignment = re.compile(
        r"(?m)^[ \t]*("
        + "|".join(sorted(RETIRED_RT56_TRANSPORT_TECH_IDS))
        + r")[ \t]*=[ \t]*1(?:[ \t]*#.*)?$"
    )
    for block in set_technology_blocks(text):
        match = assignment.search(block)
        if match:
            raise ValueError(
                f"{label}: retired RT56 technology {match.group(1)!r} remains "
                "in set_technology"
            )


