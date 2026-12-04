#20261203_kpopmodder: Preserve build_rt56_map state history in the legacy public namespace.
def build_states() -> dict[str, bytes]:
    results: dict[str, bytes] = {}
    combined_map = {**PROVINCE_ID_MAP, **STATE_ID_MAP}
    for old_state, source_name in HOK_STATE_SOURCES.items():
        new_state = STATE_ID_MAP.get(old_state, old_state)
        if old_state == 528:
            source = RT56_ROOT / "history/states/528-Nagasaki.txt"
            data = source.read_bytes()
            province_pattern = re.compile(rb"(provinces\s*=\s*\{)(.*?)(\})", re.DOTALL)
            match = province_pattern.search(data)
            if not match:
                raise BuildError("could not locate RT56 state 528 province list")
            province_body, replacements = re.subn(
                rb"(?<![0-9])10011(?![0-9])", b"", match.group(2), count=1
            )
            if replacements != 1:
                raise BuildError("RT56 state 528 no longer contains Tsushima province 10011 once")
            data = data[: match.start(2)] + province_body + data[match.end(2) :]
            results[f"history/states/{STATE_OUTPUT_NAMES[new_state]}"] = data
            continue

        source = HOK_ROOT / "history/states" / source_name
        data = replace_numeric_tokens(source.read_bytes(), combined_map)
        if b"state_victory_points" in data:
            raise BuildError(f"donor state {old_state} unexpectedly already has RT56 VP hooks")

        def add_vp_hook(match: re.Match[bytes]) -> bytes:
            block = match.group(0)
            numbers = re.findall(rb"[0-9]+", re.sub(rb"#.*", b"", block))
            if len(numbers) < 2:
                raise BuildError(f"malformed victory-point block in state {old_state}: {block!r}")
            province = numbers[0]
            return block + b"\n\t\tadd_to_array = { state_victory_points = " + province + b" }"

        data = re.sub(rb"victory_points\s*=\s*\{[^{}]*\}", add_vp_hook, data)
        output_name = STATE_OUTPUT_NAMES[new_state]
        results[f"history/states/{output_name}"] = data
    if set(results) != {f"history/states/{name}" for name in STATE_OUTPUT_NAMES.values()}:
        raise BuildError("state output manifest is inconsistent")
    return results


