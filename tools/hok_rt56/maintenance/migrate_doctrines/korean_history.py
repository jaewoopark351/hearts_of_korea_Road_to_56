#20261203_kpopmodder: Preserve migrate_doctrines korean history in the legacy public namespace.
def build_kor(source: Path) -> bytes:
    text, bom, newline = normalized_source(source)
    text = replace_once(
        text,
        '\nif = {\n\tlimit = { has_dlc = "By Blood Alone" }\n'
        '\t\tset_technology = {\n\t\t\taa_lmg = 1\n',
        '\n# RT56 globally activates transport_plane_equipment_1; its former unlock '\
        'technologies are not registered.\n'
        'if = {\n\tlimit = { has_dlc = "By Blood Alone" }\n'
        '\t\tset_technology = {\n\t\t\taa_lmg = 1\n',
        f"{source.name} RT56 transport-plane contract comment",
    )
    text = replace_once(
        text,
        "\t\t\tbba_early_transport_plane = 1\n",
        "",
        f"{source.name} retired BBA transport technology",
    )
    text = replace_once(
        text,
        "\t\t\tearly_transport_plane = 1\n",
        "",
        f"{source.name} retired legacy transport technology",
    )
    old = (
        "\tfuel_silos = 1\n"
        "\t\n"
        "\t#doctrines#\n"
        "\tsuperior_firepower = 1\n"
        "\ttrade_interdiction = 1\n"
        "\tformation_flying = 1\n"
        "}\n"
    )
    new = "\tfuel_silos = 1\n}\n\n" + KOR_ROOTS + "\n"
    text = replace_once(text, old, new, source.name)
    assert_no_legacy_doctrine_tech(text, source.relative_to(HOK_ROOT))
    assert_no_retired_transport_tech(text, source.relative_to(HOK_ROOT))
    return encode_like(text, bom, newline)


