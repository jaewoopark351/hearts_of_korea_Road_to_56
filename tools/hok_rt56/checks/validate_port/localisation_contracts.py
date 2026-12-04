#20261203_kpopmodder: Preserve validate_port localisation contracts in the legacy public namespace.
def check_localisation(result: Validation) -> None:
    root = ROOT / "localisation"
    keys_by_locale: dict[str, dict[str, list[tuple[str, int]]]] = defaultdict(
        lambda: defaultdict(list)
    )
    file_count = 0
    key_count = 0
    before = len(result.errors)
    #20261020_kpopmodder: Include the inherited versionless names in the English/Korean integrity and reference checks.
    key_pattern = re.compile(r'^[ \t]*([^#\s][^:]*):[0-9]*[ \t]+"')

    for path in sorted(root.rglob("*.yml")):
        file_count += 1
        raw = path.read_bytes()
        if not raw.startswith(b"\xef\xbb\xbf"):
            result.error(f"{relative(path)}: localisation file lacks UTF-8 BOM")
        try:
            text = raw.decode("utf-8-sig")
        except UnicodeDecodeError as exc:
            result.error(f"{relative(path)}: invalid UTF-8 ({exc})")
            continue
        parts = path.relative_to(root).parts
        locale = parts[0] if parts else "unknown"
        expected_header = f"l_{locale}:"
        first_content = next(
            (line.strip() for line in text.splitlines() if line.strip() and not line.lstrip().startswith("#")),
            "",
        )
        if first_content != expected_header:
            result.error(
                f"{relative(path)}: expected header {expected_header!r}, got {first_content!r}"
            )

        seen_in_file: dict[str, int] = {}
        for number, line in enumerate(text.splitlines(), start=1):
            match = key_pattern.match(line)
            if not match:
                continue
            key = match.group(1).strip()
            key_count += 1
            if key in seen_in_file:
                result.error(
                    f"{relative(path)}:{number}: duplicate localisation key {key!r}; "
                    f"first at line {seen_in_file[key]}"
                )
            else:
                seen_in_file[key] = number
            keys_by_locale[locale][key].append((relative(path), number))

    for locale, keys in sorted(keys_by_locale.items()):
        for key, locations in sorted(keys.items()):
            unique_files = {location[0] for location in locations}
            if len(unique_files) > 1:
                #20261110_kpopmodder: Permit only hash-verified equipment source/override pairs, never arbitrary replace-folder duplicates.
                from korean_equipment_localisation import intentional_duplicate
                try:
                    if intentional_duplicate(locale, key, unique_files):
                        continue
                except (OSError, KeyError, ValueError) as exc:
                    result.error(f"localisation/{locale}: equipment override contract: {exc}")
                rendered = ", ".join(f"{path}:{line}" for path, line in locations[:4])
                result.error(
                    f"localisation/{locale}: key {key!r} defined in multiple compat files: {rendered}"
                )

    if len(result.errors) == before:
        result.passed(
            f"localisation: {file_count} files, {key_count} keys; BOM/header/unique keys or registered equipment override pairs pass"
        )


def localisation_keys(root: Path, locale: str) -> set[str]:
    keys: set[str] = set()
    pattern = re.compile(r'^[ \t]*([^#\s][^:]*):[0-9]*[ \t]+"')
    directory = root / "localisation" / locale
    if not directory.is_dir():
        return keys
    for path in directory.rglob("*.yml"):
        try:
            text = path.read_bytes().decode("utf-8-sig")
        except UnicodeDecodeError:
            continue
        for line in text.splitlines():
            match = pattern.match(line)
            if match:
                keys.add(match.group(1).strip())
    return keys


def check_hok_event_assets_and_localisation(result: Validation) -> None:
    before = len(result.errors)
    locale_sets = {
        locale: localisation_keys(ROOT, locale) for locale in ("english", "korean")
    }
    loc_reference = re.compile(
        r"(?m)^[ \t]*(?:title|desc|name)[ \t]*=[ \t]*"
        # [2026-09-22]_kpopmodder: Check the new namespace as well as inherited HOK event strings.
        r"((?:kor_events|KOR_events|newsk|hokRagnarok|HOK_KOR_democratic_expansion)\.[A-Za-z0-9_.-]+)"
    )
    picture_reference = re.compile(
        r"(?m)^[ \t]*picture[ \t]*=[ \t]*([A-Za-z0-9_.-]+)"
    )

    used_pictures: dict[str, list[tuple[str, int]]] = defaultdict(list)
    for relative_name in HOK_EVENT_FILES:
        path = ROOT / relative_name
        text = read_utf8(path)
        for match in loc_reference.finditer(text):
            key = match.group(1)
            for locale, keys in locale_sets.items():
                if key not in keys:
                    result.error(
                        f"{relative_name}:{line_number(text, match.start())}: "
                        f"missing compat {locale} localisation key {key!r}"
                    )
        for match in picture_reference.finditer(text):
            used_pictures[match.group(1)].append(
                (relative_name, line_number(text, match.start()))
            )

    defined_pictures: set[str] = set()
    sprite_pattern = re.compile(r'(?m)^[ \t]*name[ \t]*=[ \t]*"([A-Za-z0-9_.-]+)"')
    for source_root in (ROOT, RT56_ROOT, VANILLA_ROOT):
        interface_root = source_root / "interface"
        if not interface_root.is_dir():
            continue
        for path in interface_root.rglob("*.gfx"):
            try:
                text = path.read_bytes().decode("utf-8-sig")
            except UnicodeDecodeError:
                continue
            defined_pictures.update(sprite_pattern.findall(text))

    for picture, locations in sorted(used_pictures.items()):
        if picture in defined_pictures:
            continue
        rendered = ", ".join(f"{path}:{line}" for path, line in locations)
        result.error(f"undefined event picture {picture!r}: {rendered}")

    if len(result.errors) == before:
        result.passed(
            "HOK events: English/Korean localisation and picture references resolve"
        )


