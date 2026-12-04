#20261203_kpopmodder: Preserve prune_non_korean_content path protection in the legacy public namespace.
def safe_path(relative: str) -> Path:
    path = (REPO_ROOT / Path(relative)).resolve()
    try:
        path.relative_to(REPO_ROOT)
    except ValueError as exc:
        raise PruneError(f"path escapes repository: {path}") from exc
    return path


