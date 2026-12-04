#20261203_kpopmodder: Preserve validate_port descriptor contract in the legacy public namespace.
def check_descriptor(result: Validation) -> None:
    path = ROOT / "descriptor.mod"
    text = read_utf8(path)
    dependencies = re.search(r"(?s)dependencies\s*=\s*\{(.*?)\}", text)
    names = re.findall(r'"([^"]+)"', dependencies.group(1)) if dependencies else []
    #20261110_kpopmodder: Require the reviewed ordering edge without relaxing the descriptor's other byte contracts.
    from korean_equipment_localisation import descriptor_bytes
    expected_dependencies = ["The Road to 56", "Korean Language", "The Road to 56 Korean Translation"]
    if path.read_bytes() != descriptor_bytes():
        result.error("descriptor.mod: differs from the exact registered dependency-edge output")
    if names != expected_dependencies:
        result.error(
            "descriptor.mod: expected the recorded development dependencies "
            f"{expected_dependencies}, got {names}"
        )
    if not re.search(r'(?m)^version\s*=\s*"0\.1\.0-dev"\s*$', text):
        result.error("descriptor.mod: development version must be 0.1.0-dev")
    if not re.search(r'(?m)^supported_version\s*=\s*"1\.19\.\*"\s*$', text):
        result.error("descriptor.mod: supported_version must be 1.19.*")
    remote_ids = re.findall(r'(?m)^remote_file_id\s*=\s*"([0-9]+)"\s*$', text)
    if remote_ids != [EXPECTED_COMPAT_REMOTE_FILE_ID]:
        result.error(
            "descriptor.mod: expected recorded compatibility remote_file_id "
            f"{EXPECTED_COMPAT_REMOTE_FILE_ID}, got {remote_ids}"
        )
    for forbidden in ("replace_path", "path="):
        if re.search(rf"(?m)^\s*{re.escape(forbidden)}", text):
            result.error(f"descriptor.mod: forbidden active field {forbidden}")
    if not any(error.startswith("descriptor.mod:") for error in result.errors):
        result.passed(
            "descriptor: retained RT56/Korean Language plus recorded RTK ordering edge; "
            f"compatibility item {EXPECTED_COMPAT_REMOTE_FILE_ID}; no path/replace_path"
        )


