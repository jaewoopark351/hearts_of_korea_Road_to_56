#20261203_kpopmodder: Preserve upstream_cndp localisation in the legacy public namespace.
def _localisation(donor_root: Path, language: str) -> bytes:
    relative = f"localisation/{language}/HOK_KOR_cndp_state_development_l_{language}.yml"
    raw = _read(donor_root, relative)
    if not raw.startswith(b"\xef\xbb\xbf"):
        raise ValueError(f"CNDP localisation lacks its BOM: {relative}")
    text = raw.decode("utf-8-sig")
    rows = list(_ROW.finditer(text))
    keys = [row["key"] for row in rows]
    expected = {"HOK_KOR_cndp_project_rules", "HOK_KOR_cndp_meaningful_space", SUCCESS_FLAG}
    expected.update(key + suffix for key in NEW_IDS for suffix in ("", "_desc"))
    if len(keys) != 29 or set(keys) != expected:
        raise ValueError(f"unexpected CNDP localisation key set: {relative}")
    if language == "english":
        translations = {
            "HOK_KOR_cndp_project_rules": "Cancelled projects can be restarted, but Political Power is not refunded. Completion rewards are granted once per state.",
            "HOK_KOR_cndp_meaningful_space": "There must be room to expand factory construction capacity.",
            SUCCESS_FLAG: "The state's national development project is complete",
        }
        for region, name, description in zip(REGIONS, _NAMES, _DESCRIPTIONS):
            key = "HOK_KOR_cndp_develop_" + region
            if region in {"hwanghaenam", "pyeonganbuk", "hamgyeongnam"}:
                description += " This project cannot begin unless additional capacity can be demonstrated within the factory construction limits."
            translations[key] = "Develop " + name
            translations[key + "_desc"] = description + "\\n\\n$HOK_KOR_cndp_project_rules$"
        text = _ROW.sub(lambda row: row["prefix"] + '"' + translations[row["key"]] + '"' + row["suffix"], text)
        if re.search(r"[\uac00-\ud7a3]", text):
            raise ValueError("untranslated Korean text in English CNDP output")
    header, body = text.split("\n", 1)
    text = header + "\n" + _NOTE + _newline(text) + body
    return b"\xef\xbb\xbf" + text.encode("utf-8")


