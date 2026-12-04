#20261203_kpopmodder: Preserve migrate_doctrines output composition in the legacy public namespace.
def build_outputs() -> dict[Path, bytes]:
    verify_sources()
    verify_reference_contract()
    outputs = {}
    for relative in COUNTRY_FILES:
        source = HOK_ROOT / relative
        outputs[relative] = (
            build_kor(source) if relative.name.startswith("KOR ") else build_mobile_country(source)
        )
    return outputs


