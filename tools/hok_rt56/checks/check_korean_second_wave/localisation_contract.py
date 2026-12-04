#20261203_kpopmodder: Preserve check_korean_second_wave localisation contract in the legacy public namespace.
def localisation_payloads() -> dict[str, bytes]:
    #20261107_kpopmodder: Audit old localisation pairs only after verified state-split reversal.
    return {Path(path).as_posix(): read_check_payload(ROOT / path) for path in SECOND_WAVE_RUNTIME_PATHS if Path(path).suffix == ".yml"}


def check_localisation(payloads: dict[str, bytes], groups: dict[str, dict[str, Block]], added: set[str]) -> None:
    require(len(payloads) == 22, "expected eleven localisation pairs")
    keys = {language: set() for language in ("english", "korean")}
    for relative, data in payloads.items():
        language = Path(relative).parts[1]
        expected = expected_payload(relative)
        #20261020_kpopmodder: The strict translation projection retains every historical source/geography byte assertion.
        historical = remove_english_translation(relative, data)
        require(historical == expected, f"localisation differs from immutable source/geography contract: {relative}")
        require(data.startswith(b"\xef\xbb\xbf" + f"l_{language}:".encode()), f"localisation BOM/header changed: {relative}")
        found = re.findall(r"(?m)^\s+([A-Za-z0-9_.-]+):\d*\s", data.decode("utf-8-sig"))
        require(len(found) == len(set(found)) and not keys[language] & set(found), f"duplicate new localisation: {relative}")
        keys[language].update(found)
        if language == "english":
            counterpart = relative.replace("/english/", "/korean/").replace("_l_english.yml", "_l_korean.yml")
            require(counterpart in payloads and historical.decode("utf-8-sig").splitlines()[1:] == remove_english_translation(counterpart, payloads[counterpart]).decode("utf-8-sig").splitlines()[1:], f"paired Korean-content localisation diverged: {relative}")
    required = added | set(groups["idea"]) | set(groups["decision"]) | set(groups["category"]) | set(groups["dynamic"])
    required |= {identifier + "_desc" for identifier in required}
    for language in keys:
        require(required <= keys[language], f"missing {language} new definition keys: {sorted(required - keys[language])}")


#20261011_kpopmodder: Recover the exact pre-missile map beneath only the three audited removals and one HOK restoration.
