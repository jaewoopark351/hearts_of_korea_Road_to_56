#20261203_kpopmodder: Preserve validate_port retired tokens in the legacy public namespace.
def line_number(text: str, offset: int) -> int:
    return text.count("\n", 0, offset) + 1


def check_banned_tokens(result: Validation) -> None:
    before = len(result.errors)
    for path in iter_runtime_text_files():
        try:
            text = read_utf8(path)
        except UnicodeDecodeError:
            continue
        for label, pattern in BANNED_TOKEN_PATTERNS.items():
            match = pattern.search(text)
            if match:
                result.error(
                    f"{relative(path)}:{line_number(text, match.start())}: {label} remains"
                )

    # Old HOK state IDs are valid RT56 IDs elsewhere in the world, so this
    # assertion is intentionally limited to non-map compat scripts.  Pinned
    # host-rebased files and map topology receive their own generator checks.
    #20261107_kpopmodder: HOK_KOR_STATE_<donor ID> is an opaque localisation key, not a retired numeric scope.
    state_pattern = re.compile(
        r"(?<![A-Za-z0-9_])(?:" + "|".join(map(str, LEGACY_HOK_STATE_IDS)) + r")(?![A-Za-z0-9_])"
    )
    for path in iter_script_files():
        if relative(path).startswith("map/"):
            continue
        text = read_utf8(path)
        match = state_pattern.search(text)
        if match:
            result.error(
                f"{relative(path)}:{line_number(text, match.start())}: legacy HOK state ID "
                f"{match.group(0)} remains in a compat script"
            )
    if len(result.errors) == before:
        result.passed("retired IDs/modules: no stale runtime token remains")


