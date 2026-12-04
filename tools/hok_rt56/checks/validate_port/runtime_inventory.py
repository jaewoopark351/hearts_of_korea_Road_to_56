#20261203_kpopmodder: Preserve validate_port runtime inventory in the legacy public namespace.
def relative(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def read_utf8(path: Path) -> str:
    return path.read_bytes().decode("utf-8-sig")


def iter_script_files() -> list[Path]:
    paths: list[Path] = []
    for root_name in (*SCRIPT_ROOTS, *EXTRA_SCRIPT_ROOTS):
        directory = ROOT / root_name
        if not directory.is_dir():
            continue
        paths.extend(
            path
            for path in directory.rglob("*")
            if path.is_file() and path.suffix.lower() in SCRIPT_SUFFIXES
        )
    return sorted(set(paths))


def iter_runtime_text_files() -> list[Path]:
    paths = set(iter_script_files())
    for directory_name in (*SCRIPT_ROOTS, "map"):
        directory = ROOT / directory_name
        if not directory.is_dir():
            continue
        paths.update(
            path
            for path in directory.rglob("*")
            if path.is_file()
            and path.suffix.lower() in {".txt", ".yml", ".csv", ".gfx", ".asset", ".gui"}
        )
    paths.add(ROOT / "descriptor.mod")
    return sorted(paths)


