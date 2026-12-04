#20261203_kpopmodder: Preserve build_east_asia_overrides output protection in the legacy public namespace.
def _preflight_content_outputs(outputs: dict) -> None:
    #20261108_kpopmodder: Reject independent edits before a whole run or an individual writer can replace them.
    from upstream_content_update import preflight_outputs
    try:
        preflight_outputs(outputs)
    except ValueError as exc:
        raise BuildError(str(exc)) from exc


def write_if_changed(relative: str, data: bytes, apply: bool) -> str:
    if apply:
        _preflight_content_outputs({relative: data})
    path = (REPO_ROOT / Path(relative)).resolve()
    try:
        path.relative_to(REPO_ROOT)
    except ValueError as exc:
        raise BuildError(f"output escapes repository: {path}") from exc
    current = path.read_bytes() if path.is_file() else None
    status = "unchanged" if current == data else "would-write"
    if apply and current != data:
        path.parent.mkdir(parents=True, exist_ok=True)
        temporary = path.with_name(path.name + ".hok-east-asia.tmp")
        temporary.write_bytes(data)
        temporary.replace(path)
        status = "written"
    return f"{status:11} {relative} {sha256(data)}"


