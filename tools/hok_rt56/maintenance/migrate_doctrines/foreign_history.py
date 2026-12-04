#20261203_kpopmodder: Preserve migrate_doctrines foreign history in the legacy public namespace.
def build_mobile_country(source: Path) -> bytes:
    text, bom, newline = normalized_source(source)
    old_roots = (
        "\tinterwar_antiair = 1\n"
        "\tmobile_warfare = 1\n"
        "\ttrade_interdiction = 1\n"
        "\tformation_flying = 1\n"
        "\tfuel_silos = 1"
    )
    text = replace_once(
        text,
        old_roots,
        "\tinterwar_antiair = 1\n\tfuel_silos = 1",
        f"{source.name} 1936 doctrine technologies",
    )
    text = replace_once(
        text,
        "\tfuel_refining = 1\n}\nif = {",
        "\tfuel_refining = 1\n}\n\n" + MOBILE_ROOTS + "\nif = {",
        f"{source.name} 1936 grand doctrines",
    )

    legacy_progress = (
        "\t\t#doctrines\n"
        "\t\tdelay = 1\n"
        "\t\telastic_defence = 1\n"
        "\t\tarmored_spearhead = 1\n"
        "\t\tschwerpunk = 1\n"
        "\t\tblitzkrieg = 1\n"
        "\t\tconvoy_interdiction_ti = 1\n"
        "\t\tunrestricted_submarine_warfare = 1\n"
        "\t\traider_patrols = 1\n"
        "\t\t#air\n"
        "\t\tformation_flying = 1\t\t\n"
        "\t\tdive_bombing = 1\n"
        "\t\tdirect_ground_support = 1\n\n"
    )
    text = replace_once(
        text,
        legacy_progress,
        "",
        f"{source.name} 1939 doctrine technologies",
    )
    text = replace_once(
        text,
        "\t\tdispersed_industry4 = 1\n\n\t}\n}",
        "\t\tdispersed_industry4 = 1\n\n\t}\n\n" + MOBILE_1939_PROGRESS + "\n}",
        f"{source.name} 1939 doctrine progress",
    )
    assert_no_legacy_doctrine_tech(text, source.relative_to(HOK_ROOT))
    return encode_like(text, bom, newline)


