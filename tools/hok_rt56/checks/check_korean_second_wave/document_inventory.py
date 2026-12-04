#20261203_kpopmodder: Preserve check_korean_second_wave document inventory in the legacy public namespace.
def documents() -> tuple[dict[str, Block], dict[str, Block]]:
    expected, current = {}, {}
    for path in runtime_paths():
        relative = Path(path).as_posix()
        if Path(relative).suffix not in (".txt", ".gfx"):
            continue
        expected[relative] = expected_script(relative)
        #20261107_kpopmodder: Preserve the exact earlier source contracts beneath the separately checked split layer.
        current[relative] = parse(historical_civic_payload(relative, read_check_payload(ROOT / relative)).decode("utf-8-sig"))
    return current, expected


def compare_documents(current: dict[str, Block], expected: dict[str, Block]) -> None:
    require(current.keys() == expected.keys(), "second-wave script inventory changed")
    for relative, block in expected.items():
        require(current[relative] == block, f"second-wave ordered source contract differs: {relative}")


def collect(current: dict[str, Block]) -> dict[str, dict[str, Block]]:
    result = {kind: {} for kind in ("focus", "idea", "decision", "category", "dynamic", "sprite")}
    result["focus"] = focus_blocks(current[FOCUS_PATH])
    for relative, block in current.items():
        kind, definitions = None, {}
        if relative.startswith("common/ideas/"):
            kind, definitions = "idea", named(one(one(block, "ideas"), "country"))
        elif relative.startswith("common/decisions/categories/"):
            kind, definitions = "category", named(block)
        elif relative.startswith("common/decisions/"):
            kind = "decision"
            for category in named(block).values():
                for identifier, body in named(category).items():
                    require(identifier not in definitions, f"duplicate decision: {identifier}")
                    definitions[identifier] = body
        elif relative.startswith("common/dynamic_modifiers/"):
            kind, definitions = "dynamic", named(block)
        elif relative.endswith(".gfx"):
            kind = "sprite"
            for entry in one(block, "spriteTypes"):
                require(entry.key.lower() == "spritetype" and isinstance(entry.value, tuple), "unreviewed GFX root")
                identifier = scalar(entry.value, "name")
                require(identifier not in definitions, f"duplicate sprite: {identifier}")
                definitions[identifier] = entry.value
        if kind:
            require(not definitions.keys() & result[kind].keys(), f"duplicate {kind} definitions across selected files")
            result[kind].update(definitions)
    return result


