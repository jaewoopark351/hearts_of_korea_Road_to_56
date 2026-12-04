#20261203_kpopmodder: Preserve build_integration_manifest source classification in the legacy public namespace.
def donor_files() -> list[Path]:
    result = []
    for path in HOK_ROOT.rglob("*"):
        if not path.is_file():
            continue
        relative = path.relative_to(HOK_ROOT)
        if relative.parts[0] in {".git", "docs"}:
            continue
        result.append(path)
    return sorted(result, key=lambda path: path.relative_to(HOK_ROOT).as_posix().lower())


def resolve_rule(relative: str, suffix: str, rt_collision: bool) -> Rule:
    # [2026-09-22]_kpopmodder: An ADD decision cannot silently become a new host override after RT56 drift.
    if relative in KOREAN_UPDATE_ADDITIONS and rt_collision:
        raise RuntimeError(f"new Korean ADD path now collides with RT56: {relative}")
    rule = EXPLICIT.get(relative)
    if rule is not None:
        return rule
    if rt_collision:
        raise RuntimeError(f"unclassified exact-path RT56 collision: {relative}")
    if suffix.lower() in BINARY_SUFFIXES:
        return same_path("ASSET_COPY", "RT56과 같은 경로가 없는 HOK 고유 자산; provenance 유지")
    return same_path("ADD", "RT56과 같은 경로가 없는 HOK 고유 콘텐츠/메타데이터")


def output_description(relative: str, rule: Rule) -> tuple[str, str, str]:
    if rule.integration_class == "USE_RT56":
        host = RT56_ROOT / relative
        if host.is_file():
            return f"RT56:{relative}", sha256(host), "OMITTED_HOST_OWNED"
        return "(omitted; RT56/vanilla scope retained)", "", "OMITTED_OUT_OF_SCOPE"

    outputs = tuple(relative if item == "{same}" else item for item in rule.outputs)
    if not outputs:
        outputs = (relative,)
    hashes: list[str] = []
    for item in outputs:
        path = REPO_ROOT / item
        if not path.is_file():
            raise RuntimeError(f"classified output is missing: {relative} -> {item}")
        if item == PROSPECTING_AUDIO and path.read_bytes() == read_prospecting_audio():
            hashes.append(sha256(HOK_ROOT / item))
        else:
            hashes.append(historical_output_sha256(item))
    if rule.integration_class == "ASSET_COPY":
        donor_hash = sha256(HOK_ROOT / relative)
        if outputs != (relative,) or hashes != [donor_hash]:
            raise RuntimeError(
                f"ASSET_COPY must preserve donor bytes at the same path: {relative}"
            )
    hash_cell = hashes[0] if len(hashes) == 1 else " | ".join(
        f"{path}={digest}" for path, digest in zip(outputs, hashes)
    )
    status = "GENERATED" if rule.integration_class in {"THREE_WAY_MERGE", "BINARY_MERGE"} else "SHIPPED"
    return " | ".join(outputs), hash_cell, status


#20261010_kpopmodder: Keep unchanged generated outputs attributed to their actual historical host base after Steam source drift.
