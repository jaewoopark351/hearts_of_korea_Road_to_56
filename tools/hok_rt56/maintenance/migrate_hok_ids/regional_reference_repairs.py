#20261203_kpopmodder: Preserve migrate_hok_ids regional reference repairs in the legacy public namespace.
def repair_manchuria_state_coverage(relative: str, data: bytes) -> bytes:
    """Rebase HOK's Manchuria acquisition paths onto RT56's state model."""
    bom = data.startswith(b"\xef\xbb\xbf")
    text = (data[3:] if bom else data).decode("utf-8")
    split_controls = tuple(
        f"controls_state = {state_id}" for state_id in RT56_MANCHURIA_SPLIT_STATE_IDS
    )
    split_full_controls = tuple(
        f"has_full_control_of_state = {state_id}"
        for state_id in RT56_MANCHURIA_SPLIT_STATE_IDS
    )
    split_transfers = tuple(
        f"transfer_state = {state_id}" for state_id in RT56_MANCHURIA_SPLIT_STATE_IDS
    )
    split_core_scopes = tuple(
        f"{state_id} = {{ add_core_of = ROOT }}"
        for state_id in RT56_MANCHURIA_SPLIT_STATE_IDS
    )
    split_separatism_scopes = tuple(
        f"{state_id} = {{ add_dynamic_modifier = {{ modifier = chinese_separatism }} }}"
        for state_id in RT56_MANCHURIA_SPLIT_STATE_IDS
    )

    if relative == "common/decisions/KOR_decision.txt":
        def repair_triumph(block: str) -> str:
            block = replace_unique_line(
                block,
                "#controls_state = 745 #dalian",
                "controls_state = 745 #dalian",
                "Manchuria triumph Dalian control",
            )
            block = insert_lines_after_unique(
                block,
                "controls_state = 715 #liaoning",
                ("controls_state = 610", *split_controls),
                "Manchuria triumph control set",
            )
            block = insert_lines_after_unique(
                block,
                "610 = { add_core_of = ROOT }",
                split_core_scopes,
                "Manchuria triumph core set",
            )
            block = insert_lines_after_unique(
                block,
                "610 = { add_dynamic_modifier = { modifier = chinese_separatism } }",
                split_separatism_scopes,
                "Manchuria triumph separatism set",
            )
            block = replace_unique_line(
                block,
                "#transfer_state = 610",
                "transfer_state = 610",
                "Manchuria triumph Jehol transfer",
            )
            block = insert_lines_after_unique(
                block,
                "transfer_state = 716",
                ("transfer_state = 745",),
                "Manchuria triumph Dalian transfer",
            )
            return insert_lines_after_unique(
                block,
                "transfer_state = 610",
                split_transfers,
                "Manchuria triumph split-state transfers",
            )

        text = update_block(
            text,
            assignment_block_span(text, "kor_triumph_for_the_manchuria"),
            repair_triumph,
        )

        def repair_defeat_japan(block: str) -> str:
            subject_gate_comment = (
                "# Keep the peace decision available if RT56 ends MAN's Japanese "
                "subject relationship first."
            )
            for section_name in ("available", "visible"):
                block = update_block(
                    block,
                    assignment_block_span(block, section_name),
                    lambda section, section_name=section_name: replace_unique_line(
                        section,
                        "MAN = { is_subject_of = JAP }",
                        subject_gate_comment,
                        f"Defeat Japan {section_name} Manchukuo subject gate",
                    ),
                )
            block = replace_unique_line(
                block,
                "#has_full_control_of_state = 610",
                "has_full_control_of_state = 610",
                "Defeat Japan Jehol control",
            )
            block = insert_lines_after_unique(
                block,
                "has_full_control_of_state = 610",
                split_full_controls,
                "Defeat Japan control set",
            )
            return insert_lines_after_unique(
                block,
                "transfer_state = 610",
                split_transfers,
                "Defeat Japan transfer tooltip",
            )

        text = update_block(
            text,
            assignment_block_span(text, "KOR_defeat_japan"),
            repair_defeat_japan,
        )

    elif relative == "events/korea.txt":
        def repair_peace(block: str) -> str:
            block = insert_lines_after_unique(
                block,
                "transfer_state = 610",
                split_transfers,
                "Japan peace split-state transfers",
            )

            state_core_line = "remove_core_of = MAN"
            state_core_counts = {
                state_id: sum(
                    stripped_line(candidate_line)
                    == f"{state_id} = {{ {state_core_line} }}"
                    for candidate_line in block.splitlines()
                )
                for state_id in MANCHURIA_STATE_IDS
            }
            legacy_core_lines = tuple(
                f"remove_state_core = {state_id}"
                for state_id in MANCHURIA_STATE_IDS
            )
            legacy_core_counts = {
                line: sum(
                    stripped_line(candidate_line) == line
                    for candidate_line in block.splitlines()
                )
                for line in legacy_core_lines
            }
            if all(count == 1 for count in state_core_counts.values()):
                if any(legacy_core_counts.values()):
                    raise ValueError(
                        "Japan peace Manchukuo core removal: legacy country-scope "
                        "effects remain beside state-scope effects"
                    )
            elif any(state_core_counts.values()):
                raise ValueError(
                    "Japan peace Manchukuo core removal: partial state-scope "
                    f"conversion: {state_core_counts}"
                )
            else:
                block = insert_lines_after_unique(
                    block,
                    "remove_state_core = 610",
                    tuple(
                        f"remove_state_core = {state_id}"
                        for state_id in RT56_MANCHURIA_SPLIT_STATE_IDS
                    ),
                    "Japan peace Manchukuo core removal",
                )
                legacy_core_counts = {
                    line: sum(
                        stripped_line(candidate_line) == line
                        for candidate_line in block.splitlines()
                    )
                    for line in legacy_core_lines
                }
                if any(count != 1 for count in legacy_core_counts.values()):
                    raise ValueError(
                        "Japan peace Manchukuo core removal: unexpected legacy "
                        f"effect counts: {legacy_core_counts}"
                    )
                man_core_spans = assignment_block_spans_with_lines(
                    block, "MAN", legacy_core_lines
                )
                if len(man_core_spans) != 1:
                    raise ValueError(
                        "Japan peace Manchukuo core removal: expected one legacy "
                        f"MAN block, got {len(man_core_spans)}"
                    )
                start, end = man_core_spans[0]
                header = re.match(r"([ \t]*)MAN[ \t]*=[ \t]*\{", block[start:end])
                if header is None:
                    raise ValueError(
                        "Japan peace Manchukuo core removal: cannot identify "
                        "legacy MAN block indentation"
                    )
                newline = "\r\n" if "\r\n" in block else "\n"
                indentation = header.group(1)
                replacement = newline.join(
                    f"{indentation}{state_id} = {{ {state_core_line} }}"
                    for state_id in MANCHURIA_STATE_IDS
                )
                block = block[:start] + replacement + block[end:]

            annex_lines = (
                "annex_country = {",
                "target = MAN",
                "transfer_troops = yes",
            )
            annex_spans = assignment_block_spans_with_lines(
                block, "JAP", annex_lines
            )
            if len(annex_spans) != 1:
                raise ValueError(
                    "Japan peace Manchukuo annex: expected one JAP annex block, "
                    f"got {len(annex_spans)}"
                )
            guard_lines = (
                "limit = {",
                "MAN = {",
                "exists = yes",
                "is_subject_of = JAP",
                "JAP = {",
                *annex_lines,
            )
            guard_spans = assignment_block_spans_with_lines(
                block, "if", guard_lines
            )
            annex_start, annex_end = annex_spans[0]
            if len(guard_spans) == 1:
                guard_start, guard_end = guard_spans[0]
                if not (guard_start < annex_start and annex_end < guard_end):
                    raise ValueError(
                        "Japan peace Manchukuo annex: annex block is outside its guard"
                    )
            elif guard_spans:
                raise ValueError(
                    "Japan peace Manchukuo annex: expected at most one guard, "
                    f"got {len(guard_spans)}"
                )
            else:
                containing_if_blocks = [
                    span
                    for span in assignment_block_spans_with_lines(block, "if", ())
                    if span[0] < annex_start and annex_end < span[1]
                ]
                if containing_if_blocks:
                    raise ValueError(
                        "Japan peace Manchukuo annex: refusing to wrap an "
                        "unexpected nested annex block"
                    )

                annex_block = block[annex_start:annex_end]
                header = re.match(r"([ \t]*)JAP[ \t]*=[ \t]*\{", annex_block)
                if header is None:
                    raise ValueError(
                        "Japan peace Manchukuo annex: cannot identify JAP indentation"
                    )
                newline = "\r\n" if "\r\n" in block else "\n"
                indentation = header.group(1)
                indented_annex = newline.join(
                    "\t" + line for line in annex_block.splitlines()
                )
                guarded_annex = newline.join(
                    (
                        f"{indentation}# Safely handle a surviving MAN if RT56 changes its Japanese subject status.",
                        f"{indentation}if = {{",
                        f"{indentation}\tlimit = {{",
                        f"{indentation}\t\tMAN = {{",
                        f"{indentation}\t\t\texists = yes",
                        f"{indentation}\t\t\tis_subject_of = JAP",
                        f"{indentation}\t\t}}",
                        f"{indentation}\t}}",
                        indented_annex,
                        f"{indentation}}}",
                    )
                )
                block = (
                    block[:annex_start] + guarded_annex + block[annex_end:]
                )

            block = replace_unique_line(
                block,
                "# RT56 can end MAN's Japanese subject relationship first.",
                "# Safely handle a surviving MAN if RT56 changes its Japanese subject status.",
                "Japan peace Manchukuo survival comment",
            )
            guard_spans = assignment_block_spans_with_lines(
                block, "if", guard_lines
            )
            if len(guard_spans) != 1:
                raise ValueError(
                    "Japan peace Manchukuo annex: guarded output is not unique"
                )
            guard_start, guard_end = guard_spans[0]

            man_peace_guard_lines = (
                "limit = {",
                "MAN = {",
                "exists = yes",
                "has_war_with = KOR",
                "white_peace = KOR",
            )
            man_peace_guard_spans = assignment_block_spans_with_lines(
                block, "if", man_peace_guard_lines
            )
            if len(man_peace_guard_spans) == 1:
                peace_start, peace_end = man_peace_guard_spans[0]
                if not (peace_start < peace_end < guard_start):
                    raise ValueError(
                        "Japan peace Manchukuo war cleanup: guard must precede annex"
                    )
                return block
            if man_peace_guard_spans:
                raise ValueError(
                    "Japan peace Manchukuo war cleanup: expected at most one guard, "
                    f"got {len(man_peace_guard_spans)}"
                )
            partial_man_peace = assignment_block_spans_with_lines(
                block, "MAN", ("white_peace = KOR",)
            ) + assignment_block_spans_with_lines(
                block, "MAN", ("exists = yes", "has_war_with = KOR")
            )
            if partial_man_peace:
                raise ValueError(
                    "Japan peace Manchukuo war cleanup: partial or displaced guard"
                )

            guard_block = block[guard_start:guard_end]
            header = re.match(r"([ \t]*)if[ \t]*=[ \t]*\{", guard_block)
            if header is None:
                raise ValueError(
                    "Japan peace Manchukuo war cleanup: cannot identify indentation"
                )
            newline = "\r\n" if "\r\n" in block else "\n"
            indentation = header.group(1)
            guarded_man_peace = newline.join(
                (
                    f"{indentation}# A surviving MAN may still be at war with Korea.",
                    f"{indentation}if = {{",
                    f"{indentation}\tlimit = {{",
                    f"{indentation}\t\tMAN = {{",
                    f"{indentation}\t\t\texists = yes",
                    f"{indentation}\t\t\thas_war_with = KOR",
                    f"{indentation}\t\t}}",
                    f"{indentation}\t}}",
                    f"{indentation}\tMAN = {{",
                    f"{indentation}\t\twhite_peace = KOR",
                    f"{indentation}\t}}",
                    f"{indentation}}}",
                )
            )
            return (
                block[:guard_start]
                + guarded_man_peace
                + newline
                + block[guard_start:]
            )

        text = update_block(
            text,
            identified_block_span(text, "country_event", "kor_events.1"),
            repair_peace,
        )

        def repair_manschluss_accept(block: str) -> str:
            block = insert_lines_after_unique(
                block,
                "transfer_state = 716",
                ("transfer_state = 745",),
                "Manschluss Dalian transfer",
            )
            return insert_lines_after_unique(
                block,
                "transfer_state = 610",
                split_transfers,
                "Manschluss split-state transfers",
            )

        text = update_block(
            text,
            identified_block_span(text, "country_event", "kor_events.14"),
            repair_manschluss_accept,
        )

    elif relative == "common/on_actions/gookppong_on_actions.txt":
        text = insert_lines_after_unique(
            text,
            "transfer_state = 610",
            split_transfers,
            "Gookppong split-state transfers",
        )
        text = insert_lines_after_unique(
            text,
            "610 = { add_core_of = KOR }",
            tuple(
                f"{state_id} = {{ add_core_of = KOR }}"
                for state_id in RT56_MANCHURIA_SPLIT_STATE_IDS
            ),
            "Gookppong split-state Korean cores",
        )
        text = insert_lines_after_unique(
            text,
            "610 = { add_dynamic_modifier = { modifier = chinese_separatism } }",
            split_separatism_scopes,
            "Gookppong split-state separatism",
        )
        text = insert_state_blocks_after(
            text,
            610,
            RT56_MANCHURIA_SPLIT_STATE_IDS,
            ("remove_core_of = MAN", "remove_core_of = CHI", "remove_core_of = PRC"),
            "Gookppong split-state Chinese core removal",
        )
        split_unit_cleanup = tuple(
            f"delete_unit = {{ state = {state_id} }}"
            for state_id in RT56_MANCHURIA_SPLIT_STATE_IDS
        )
        for country in ("JAP", "MAN"):
            text = update_block(
                text,
                assignment_block_span(text, country),
                lambda block, country=country: insert_lines_after_unique(
                    block,
                    "delete_unit = { state = 610 }",
                    split_unit_cleanup,
                    f"Gookppong {country} split-state unit cleanup",
                ),
            )

    elif relative == "common/national_focus/korea.txt":
        def extend_modifier_set(
            block: str, action: str, modifier: str, label: str
        ) -> str:
            return insert_lines_after_unique(
                block,
                f"610 = {{ {action} = {{ modifier = {modifier} }} }}",
                tuple(
                    f"{state_id} = {{ {action} = {{ modifier = {modifier} }} }}"
                    for state_id in RT56_MANCHURIA_SPLIT_STATE_IDS
                ),
                label,
            )

        def repair_multiethnic(block: str) -> str:
            block = extend_modifier_set(
                block,
                "remove_dynamic_modifier",
                "chinese_separatism",
                "Multiethnic embrace strong separatism removal",
            )
            return extend_modifier_set(
                block,
                "add_dynamic_modifier",
                "weakened_chinese_separatism",
                "Multiethnic embrace weakened separatism",
            )

        text = update_block(
            text,
            identified_block_span(text, "focus", "KOR_multiethnic_embrace"),
            repair_multiethnic,
        )
        text = update_block(
            text,
            identified_block_span(text, "focus", "KOR_korean_dream"),
            lambda block: extend_modifier_set(
                block,
                "remove_dynamic_modifier",
                "weakened_chinese_separatism",
                "Korean dream weakened separatism removal",
            ),
        )
        text = update_block(
            text,
            identified_block_span(
                text, "focus", "KOR_teaching_korean_to_manchurians"
            ),
            repair_multiethnic,
        )

    payload = text.encode("utf-8")
    return (b"\xef\xbb\xbf" if bom else b"") + payload


