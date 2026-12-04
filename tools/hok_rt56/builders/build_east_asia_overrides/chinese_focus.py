#20261203_kpopmodder: Preserve build_east_asia_overrides chinese focus in the legacy public namespace.
def transform_china_state_block(block: str) -> str:
    return replace_state_assignments(
        block,
        {
            527: (527, 917),
            1028: (918,),
            1029: (1144,),
            1030: (920,),
            1031: (1145, 919, 1146),
        },
        1,
        "China shared Korean state scopes",
    )


def transform_china_controls(block: str) -> str:
    mapping = {
        527: (527, 917),
        1028: (918,),
        1029: (1144,),
        1030: (920,),
        1031: (1145, 919, 1146),
    }
    for old, new_ids in mapping.items():
        pattern = re.compile(rf"(?m)^(?P<indent>[ \t]*)controls_state[ \t]*=[ \t]*{old}[ \t]*$")
        matches = list(pattern.finditer(block))
        if len(matches) != 1:
            raise BuildError(f"China secure bypass state {old}: expected once, found {len(matches)}")
        block = pattern.sub(
            lambda match: "\n".join(
                f"{match.group('indent')}controls_state = {state_id}" for state_id in new_ids
            ),
            block,
        )
    return block


def build_china_shared() -> tuple[str, TextFormat]:
    text, fmt = read_text(RT56_ROOT / "common/national_focus/china_shared_TSR.txt")
    start, end = identified_block(text, "shared_focus", "CHI_sea_commit_to_korean_independence")
    focus = text[start:end]
    focus = replace_inner_block(focus, "bypass", transform_china_state_block)
    text = text[:start] + focus + text[end:]

    start, end = identified_block(text, "shared_focus", "CHI_sea_secure_the_peninsula")
    focus = text[start:end]
    focus = replace_inner_block(focus, "available", transform_china_state_block)
    focus = replace_inner_block(focus, "bypass", transform_china_controls)
    text = text[:start] + focus + text[end:]
    return text, fmt


