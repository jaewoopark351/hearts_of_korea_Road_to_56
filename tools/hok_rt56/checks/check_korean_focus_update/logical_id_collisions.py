#20261203_kpopmodder: Preserve check_korean_focus_update logical id collisions in the legacy public namespace.
def effective_files(directory: str, suffix: str = "*.txt") -> list[Path]:
    """Project same-relative-path definitions; actual engine precedence remains unproven."""
    files: dict[str, Path] = {}
    for root in (VANILLA_ROOT, RT56_ROOT, ROOT):
        base = root / directory
        if base.is_dir():
            for path in sorted(base.rglob(suffix)):
                files[path.relative_to(base).as_posix()] = path
    return list(files.values())


def definition_ids(path: Path, kind: str) -> set[str]:
    text = path.read_bytes().decode("utf-8-sig")
    if PREFIX not in text:
        return set()
    block = read(path)
    if kind == "focus":
        return {scalar(entry.value, "id") for entry in walk(block) if entry.key in ("focus", "shared_focus") and isinstance(entry.value, tuple) and any(item.key == "id" for item in entry.value)}
    if kind == "idea":
        return {entry.key for ideas in children(block, "ideas") for group in ideas if isinstance(group.value, tuple) for entry in group.value if isinstance(entry.value, tuple)}
    if kind == "decision":
        return {entry.key for category in block if isinstance(category.value, tuple) for entry in category.value if isinstance(entry.value, tuple)}
    if kind == "event":
        return {scalar(entry.value, "id") for entry in block if entry.key == "country_event" and isinstance(entry.value, tuple)}
    return set(named(block))


# [2026-09-22]_kpopmodder: Check fresh IDs against physical host/schema databases and the compat definition closure.
def check_new_id_collisions(groups: dict[str, tuple[set[str], str]], expected_paths: set[str]) -> None:
    for kind, (identifiers, directory) in groups.items():
        for root in (ROOT, RT56_ROOT, VANILLA_ROOT):
            for path in (root / directory).rglob("*.txt"):
                relative = path.relative_to(root).as_posix()
                if kind == "decision" and "/categories/" in relative:
                    continue
                if root == ROOT and relative in expected_paths:
                    continue
                clashes = identifiers & definition_ids(path, kind)
                require(not clashes, f"new {kind} IDs collide in {path}: {sorted(clashes)}")


