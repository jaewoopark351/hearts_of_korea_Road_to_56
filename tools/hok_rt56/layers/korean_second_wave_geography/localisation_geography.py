#20261203_kpopmodder: Preserve korean_second_wave_geography localisation geography in the legacy public namespace.
def localisation_suffix(states: tuple[int, ...]) -> str:
    return " 대상 지역: " + ", ".join(f"$STATE_{state}$" for state in states) + ". 모든 대상 지역을 소유하고 완전히 통제해야 합니다."


def _transform_localisation(text: str) -> str:
    for index, group in enumerate(POLICY_FOCUS_GROUPS):
        keys = ["HOK_KOR_mc_" + suffix + "_desc" for suffix in group]
        keys.append("HOK_KOR_mc_" + POLICY_NAMES[index] + "_project_desc")
        for key in keys:
            #20260926_kpopmodder: Preserve escaped dialogue quotes in the revised donor descriptions.
            pattern = re.compile(rf'(?m)^([ \t]*{key}:0 "(?:[^"\\\r\n]|\\[^\r\n])*)("[ \t]*\r?$)')
            matches = list(pattern.finditer(text))
            if len(matches) != 1 or "$STATE_" in matches[0][1]:
                raise ValueError(f"unexpected regional localisation source: {key}")
            text = pattern.sub(lambda match: match[1] + localisation_suffix(POLICY_TARGET_STATES[index]) + match[2], text)
    newline = "\r\n" if "\r\n" in text else "\n"
    header_end = text.index(newline) + len(newline)
    return text[:header_end] + LOCALISATION_NOTE + newline + text[header_end:]


