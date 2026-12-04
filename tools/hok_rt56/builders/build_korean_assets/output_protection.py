#20261203_kpopmodder: Preserve build_korean_assets output protection in the legacy public namespace.
def preflight(outputs: dict[Path, bytes]) -> None:
    legacy = ROOT / DONOR_VOICE_REGISTRY
    if legacy.exists():
        raise RuntimeError(
            f"duplicate-prone donor registry must remain absent: {DONOR_VOICE_REGISTRY}"
        )
    errors = []
    for relative, expected in outputs.items():
        destination = (ROOT / relative).resolve()
        destination.relative_to(ROOT)
        if not destination.is_file():
            continue
        current = destination.read_bytes()
        if current == expected:
            continue
        accepted = ACCEPTED_PRIOR_OUTPUT_HASHES.get(relative)
        if accepted is None or sha256_bytes(current) != accepted:
            errors.append(f"refusing to overwrite independently changed file: {relative}")
    if errors:
        raise RuntimeError("\n".join(errors))


