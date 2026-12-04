#20261203_kpopmodder: Preserve upstream_civic_display recovery display in the legacy public namespace.
def _hide_recovery_sync(text: str) -> str:
    """Wrap only the two confirmed overflowing recovery immediate calls."""
    pattern = re.compile(r"(?ms)(^country_event = \{\n\tid = HOK_KOR_CIVIC\.(3|13)\n.*?^\timmediate = \{\n)(.*?)(^\t\})")
    found = []

    def replace(match: re.Match[str]) -> str:
        body = match[3]
        call = "\t\tHOK_KOR_sync_civic_state = yes\n"
        if body.count(call) != 1 or "hidden_effect" in body:
            raise ValueError("recovery immediate sync differs from the reviewed single call")
        found.append(int(match[2]))
        replacement = "\t\t" + _RECOVERY_NOTE + "\n\t\t" + _SYNC + "\n"
        return match[1] + body.replace(call, replacement, 1) + match[4]

    result = pattern.sub(replace, text)
    if found != [3, 13]:
        raise ValueError("recovery event allowlist differs from .3/.13")
    return result


