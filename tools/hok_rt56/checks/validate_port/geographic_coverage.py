#20261203_kpopmodder: Preserve validate_port geographic coverage in the legacy public namespace.
def _check_manchuria_state_coverage(result: Validation) -> None:
    before = len(result.errors)
    decisions = ROOT / "common/decisions/KOR_decision.txt"
    events = ROOT / "events/korea.txt"
    on_actions = ROOT / "common/on_actions/gookppong_on_actions.txt"
    focuses = ROOT / "common/national_focus/korea.txt"

    try:
        triumph_category = unique_assignment_block(
            decisions, "KOR_triumph_for_the_manchuria_category", 0
        )
        triumph = unique_nested_block(
            triumph_category,
            "kor_triumph_for_the_manchuria",
            1,
            "Manchuria triumph category",
        )
        triumph_available = unique_nested_block(
            triumph, "available", 1, "Manchuria triumph"
        )
        triumph_effect = unique_nested_block(
            triumph, "complete_effect", 1, "Manchuria triumph"
        )
        triumph_transfer = unique_nested_block(
            triumph_effect, "hidden_effect", 1, "Manchuria triumph"
        )

        defeat_category = unique_assignment_block(
            decisions, "KOR_defeat_japan_category", 0
        )
        defeat_japan = unique_nested_block(
            defeat_category, "KOR_defeat_japan", 1, "Defeat Japan category"
        )
        defeat_available = unique_nested_block(
            defeat_japan, "available", 1, "Defeat Japan"
        )
        defeat_visible = unique_nested_block(
            defeat_japan, "visible", 1, "Defeat Japan"
        )
        defeat_visible_not = unique_nested_block(
            defeat_visible, "NOT", 1, "Defeat Japan visibility"
        )
        defeat_available_kor = unique_nested_block(
            defeat_available, "KOR", 1, "Defeat Japan availability"
        )
        if scalar_values_at_depth(defeat_available, "has_war_with", 1) != ["JAP"]:
            raise ValueError("Defeat Japan: availability must require war with JAP")
        if scalar_values_at_depth(defeat_visible, "has_war_with", 1) != ["JAP"]:
            raise ValueError("Defeat Japan: visibility must require war with JAP")
        if scalar_values_at_depth(defeat_available_kor, "is_in_faction", 1) != ["no"]:
            raise ValueError("Defeat Japan: availability must require KOR factionlessness")
        if scalar_values_at_depth(defeat_visible_not, "has_global_flag", 1) != [
            "kor_defeat_japanese_army"
        ]:
            raise ValueError("Defeat Japan: unexpected completion-flag visibility gate")
        if re.search(
            r"(?<![A-Za-z0-9_])MAN(?![A-Za-z0-9_])",
            mask_comments(defeat_available),
        ):
            raise ValueError(
                "Defeat Japan: availability must not depend on MAN's subject status"
            )
        if re.search(
            r"(?<![A-Za-z0-9_])MAN(?![A-Za-z0-9_])",
            mask_comments(defeat_visible),
        ):
            raise ValueError(
                "Defeat Japan: visibility must not depend on MAN's subject status"
            )
        if scalar_values_at_depth(defeat_japan, "fire_only_once", 1) != ["yes"]:
            raise ValueError("Defeat Japan: decision must remain fire-only-once")
        defeat_effect = unique_nested_block(
            defeat_japan, "complete_effect", 1, "Defeat Japan"
        )
        defeat_tooltip = unique_nested_block(
            defeat_effect, "effect_tooltip", 1, "Defeat Japan"
        )
        defeat_request = unique_nested_block(
            defeat_effect, "JAP", 1, "Defeat Japan"
        )
        if scalar_values_at_depth(defeat_request, "country_event", 1) != [
            "kor_events.1"
        ]:
            raise ValueError("Defeat Japan: expected JAP to receive kor_events.1")

        japan_peace = unique_identified_block(
            events, "country_event", "kor_events.1", 0
        )
        peace_accept = unique_named_nested_block(
            japan_peace,
            "option",
            "name",
            "KOR_events.1.a",
            1,
            "Japan peace",
        )
        peace_recipient = unique_nested_block(
            peace_accept, "FROM", 1, "Japan peace acceptance"
        )
        if scalar_values_at_depth(peace_recipient, "white_peace", 1) != ["JAP"]:
            raise ValueError(
                "Japan peace acceptance: recipient must make white peace with JAP"
            )
        if assignment_blocks_at_depth(peace_accept, "MAN", 1):
            raise ValueError(
                "Japan peace acceptance: MAN core cleanup must use state scopes"
            )
        if re.search(
            r"(?<![A-Za-z0-9_])remove_state_core[ \t]*=",
            mask_comments(japan_peace),
        ):
            raise ValueError(
                "Japan peace acceptance: legacy country-scope core removal remains"
            )
        peace_man_core_states = matching_state_scopes(
            peace_accept, scalars=(("remove_core_of", ("MAN",)),)
        )
        all_core_removal_targets = re.findall(
            r"(?<![A-Za-z0-9_])remove_core_of[ \t]*=[ \t]*"
            r"([A-Za-z0-9_.:-]+)",
            mask_comments(japan_peace),
        )
        if all_core_removal_targets != ["MAN"] * len(MANCHURIA_STATE_IDS):
            raise ValueError(
                "Japan peace acceptance: expected exactly 15 MAN core removals, "
                f"got {all_core_removal_targets}"
            )

        annex_country_count = len(
            re.findall(
                r"(?<![A-Za-z0-9_])annex_country[ \t]*=[ \t]*\{",
                mask_comments(japan_peace),
            )
        )
        if annex_country_count != 1:
            raise ValueError(
                "Japan peace acceptance: expected exactly one annex_country block, "
                f"got {annex_country_count}"
            )

        guarded_man_peaces: list[str] = []
        for conditional in assignment_blocks_at_depth(peace_accept, "if", 1):
            limits = assignment_blocks_at_depth(conditional, "limit", 1)
            if len(limits) != 1:
                continue
            man_guards = assignment_blocks_at_depth(limits[0], "MAN", 1)
            if len(man_guards) != 1:
                continue
            man_guard = man_guards[0]
            if scalar_values_at_depth(man_guard, "exists", 1) != ["yes"]:
                continue
            if scalar_values_at_depth(man_guard, "has_war_with", 1) != ["KOR"]:
                continue
            man_effects = assignment_blocks_at_depth(conditional, "MAN", 1)
            if len(man_effects) != 1:
                continue
            if scalar_values_at_depth(man_effects[0], "white_peace", 1) != ["KOR"]:
                continue
            guarded_man_peaces.append(conditional)
        if len(guarded_man_peaces) != 1:
            raise ValueError(
                "Japan peace acceptance: expected one existing/warring MAN "
                f"white-peace guard, got {len(guarded_man_peaces)}"
            )
        man_war_trigger_count = len(
            re.findall(
                r"(?<![A-Za-z0-9_])has_war_with[ \t]*=[ \t]*KOR"
                r"(?![A-Za-z0-9_])",
                mask_comments(japan_peace),
            )
        )
        if man_war_trigger_count != 1:
            raise ValueError(
                "Japan peace acceptance: expected exactly one MAN-KOR war guard, "
                f"got {man_war_trigger_count}"
            )

        guarded_man_annexes: list[str] = []
        guarded_man_annex_conditionals: list[str] = []
        for conditional in assignment_blocks_at_depth(peace_accept, "if", 1):
            limits = assignment_blocks_at_depth(conditional, "limit", 1)
            if len(limits) != 1:
                continue
            man_guards = assignment_blocks_at_depth(limits[0], "MAN", 1)
            if len(man_guards) != 1:
                continue
            man_guard = man_guards[0]
            if scalar_values_at_depth(man_guard, "exists", 1) != ["yes"]:
                continue
            if scalar_values_at_depth(man_guard, "is_subject_of", 1) != ["JAP"]:
                continue
            japan_scopes = assignment_blocks_at_depth(conditional, "JAP", 1)
            if len(japan_scopes) != 1:
                continue
            annexes = assignment_blocks_at_depth(
                japan_scopes[0], "annex_country", 1
            )
            if len(annexes) != 1:
                continue
            annex = annexes[0]
            if scalar_values_at_depth(annex, "target", 1) != ["MAN"]:
                continue
            if scalar_values_at_depth(annex, "transfer_troops", 1) != ["yes"]:
                continue
            guarded_man_annexes.append(annex)
            guarded_man_annex_conditionals.append(conditional)
        if len(guarded_man_annexes) != 1:
            raise ValueError(
                "Japan peace acceptance: expected one MAN-exists/Japanese-subject "
                f"guarded annex, got {len(guarded_man_annexes)}"
            )
        unguarded_man_annexes = [
            annex
            for japan_scope in assignment_blocks_at_depth(peace_accept, "JAP", 1)
            for annex in assignment_blocks_at_depth(japan_scope, "annex_country", 1)
            if scalar_values_at_depth(annex, "target", 1) == ["MAN"]
        ]
        if unguarded_man_annexes:
            raise ValueError(
                "Japan peace acceptance: unguarded top-level JAP annex remains"
            )
        target_man_count = len(
            re.findall(
                r"(?<![A-Za-z0-9_])target[ \t]*=[ \t]*MAN(?![A-Za-z0-9_])",
                mask_comments(peace_accept),
            )
        )
        if target_man_count != 1:
            raise ValueError(
                "Japan peace acceptance: expected exactly one annex target MAN, "
                f"got {target_man_count}"
            )
        if peace_accept.find(guarded_man_peaces[0]) >= peace_accept.find(
            guarded_man_annex_conditionals[0]
        ):
            raise ValueError(
                "Japan peace acceptance: MAN white peace must precede guarded annex"
            )

        manschluss_request = unique_identified_block(
            events, "country_event", "kor_events.13", 0
        )
        manschluss_request_accept = unique_named_nested_block(
            manschluss_request,
            "option",
            "name",
            "kor_events.13.a",
            1,
            "Manschluss request",
        )
        manschluss_request_recipient = unique_nested_block(
            manschluss_request_accept, "KOR", 1, "Manschluss request acceptance"
        )
        require_nested_event_call(
            manschluss_request_recipient,
            "kor_events.14",
            "Manschluss request acceptance",
        )

        manschluss_accept = unique_identified_block(
            events, "country_event", "kor_events.14", 0
        )
        manschluss_option = unique_named_nested_block(
            manschluss_accept,
            "option",
            "name",
            "kor_events.14.a",
            1,
            "Manschluss acceptance",
        )
        manschluss_recipient = unique_nested_block(
            manschluss_option, "KOR", 1, "Manschluss acceptance"
        )

        gookppong = unique_assignment_block(on_actions, "on_actions", 0)
        startup = unique_nested_block(gookppong, "on_startup", 1, "Gookppong")
        startup_effect = unique_nested_block(startup, "effect", 1, "Gookppong startup")
        enabled_branch = unique_nested_block(
            startup_effect, "if", 1, "Gookppong startup"
        )
        enabled_limit = unique_nested_block(
            enabled_branch, "limit", 1, "Gookppong startup"
        )
        enabled_rule = unique_nested_block(
            enabled_limit, "has_game_rule", 1, "Gookppong startup"
        )
        if scalar_values_at_depth(enabled_rule, "rule", 1) != ["kor_gookppong_status"]:
            raise ValueError("Gookppong startup: unexpected game-rule key")
        if scalar_values_at_depth(enabled_rule, "option", 1) != ["GOOKPPONG_ENABLED"]:
            raise ValueError("Gookppong startup: unexpected game-rule option")
        gookppong_kor_blocks = [
            candidate
            for candidate in assignment_blocks_at_depth(enabled_branch, "KOR", 1)
            if numeric_values_at_depth(candidate, "transfer_state", 1)
        ]
        if len(gookppong_kor_blocks) != 1:
            raise ValueError(
                "Gookppong startup: expected one transferring KOR block, "
                f"got {len(gookppong_kor_blocks)}"
            )
        gookppong_kor = gookppong_kor_blocks[0]
        japan_cleanup = unique_nested_block(
            enabled_branch, "JAP", 1, "Gookppong startup"
        )
        man_cleanup = unique_nested_block(
            enabled_branch, "MAN", 1, "Gookppong startup"
        )

        multiethnic = unique_identified_block(
            focuses, "focus", "KOR_multiethnic_embrace", 1
        )
        multiethnic_reward = unique_nested_block(
            multiethnic, "completion_reward", 1, "Multiethnic embrace"
        )
        korean_dream = unique_identified_block(
            focuses, "focus", "KOR_korean_dream", 1
        )
        korean_dream_reward = unique_nested_block(
            korean_dream, "completion_reward", 1, "Korean dream"
        )
        teaching = unique_identified_block(
            focuses, "focus", "KOR_teaching_korean_to_manchurians", 1
        )
        teaching_reward = unique_nested_block(
            teaching, "completion_reward", 1, "Teaching Korean to Manchurians"
        )

        manschluss_focus = unique_identified_block(
            focuses, "focus", "KOR_manchulus", 1
        )
        manschluss_focus_reward = unique_nested_block(
            manschluss_focus, "completion_reward", 1, "Manschluss focus"
        )
        manschluss_focus_if = unique_nested_block(
            manschluss_focus_reward, "if", 1, "Manschluss focus"
        )
        manschluss_focus_japan = unique_nested_block(
            manschluss_focus_if, "JAP", 1, "Manschluss focus Japan branch"
        )
        require_nested_event_call(
            manschluss_focus_japan, "kor_events.13", "Manschluss focus Japan branch"
        )
        manschluss_focus_else = unique_nested_block(
            manschluss_focus_reward, "else", 1, "Manschluss focus"
        )
        manschluss_focus_man = unique_nested_block(
            manschluss_focus_else, "MAN", 1, "Manschluss focus Manchukuo branch"
        )
        require_nested_event_call(
            manschluss_focus_man,
            "kor_events.13",
            "Manschluss focus Manchukuo branch",
        )
    except (OSError, UnicodeError, ValueError) as exc:
        result.error(f"Manchuria acquisition coverage: cannot inspect reviewed blocks ({exc})")
        return

    checks = (
        (
            "Manchuria triumph control condition",
            conjunctive_numeric_values(triumph_available, "controls_state"),
            ACQUISITION_CONTROL_STATE_IDS,
        ),
        (
            "Manchuria triumph transfer",
            numeric_values_at_depth(triumph_transfer, "transfer_state", 1),
            MANCHURIA_STATE_IDS,
        ),
        (
            "Manchuria triumph Korean cores",
            matching_state_scopes(
                triumph_effect, scalars=(("add_core_of", ("ROOT",)),)
            ),
            MANCHURIA_STATE_IDS,
        ),
        (
            "Manchuria triumph separatism",
            matching_state_scopes(
                triumph_effect,
                nested_scalars=(
                    ("add_dynamic_modifier", "modifier", "chinese_separatism"),
                ),
            ),
            MANCHURIA_STATE_IDS,
        ),
        (
            "Defeat Japan control condition",
            conjunctive_numeric_values(defeat_available, "has_full_control_of_state"),
            ACQUISITION_CONTROL_STATE_IDS,
        ),
        (
            "Defeat Japan transfer tooltip",
            numeric_values_at_depth(defeat_tooltip, "transfer_state", 1),
            MANCHURIA_STATE_IDS,
        ),
        (
            "Japan peace transfer",
            numeric_values_at_depth(peace_recipient, "transfer_state", 1),
            MANCHURIA_STATE_IDS,
        ),
        (
            "Japan peace Manchukuo core removal",
            peace_man_core_states,
            MANCHURIA_STATE_IDS,
        ),
        (
            "Manschluss acceptance transfer",
            numeric_values_at_depth(manschluss_recipient, "transfer_state", 1),
            MANCHURIA_STATE_IDS,
        ),
        (
            "Gookppong transfer",
            numeric_values_at_depth(gookppong_kor, "transfer_state", 1),
            MANCHURIA_STATE_IDS,
        ),
        (
            "Gookppong Korean cores",
            matching_state_scopes(
                gookppong_kor, scalars=(("add_core_of", ("KOR",)),)
            ),
            MANCHURIA_STATE_IDS,
        ),
        (
            "Gookppong separatism",
            matching_state_scopes(
                gookppong_kor,
                nested_scalars=(
                    ("add_dynamic_modifier", "modifier", "chinese_separatism"),
                ),
            ),
            MANCHURIA_STATE_IDS,
        ),
        (
            "Gookppong Chinese core removal",
            matching_state_scopes(
                gookppong_kor,
                scalars=(("remove_core_of", ("MAN", "CHI", "PRC")),),
            ),
            MANCHURIA_STATE_IDS,
        ),
        (
            "Gookppong Japanese unit cleanup",
            delete_unit_state_values(japan_cleanup),
            MANCHURIA_STATE_IDS,
        ),
        (
            "Gookppong Manchukuo unit cleanup",
            delete_unit_state_values(man_cleanup),
            MANCHURIA_STATE_IDS,
        ),
        (
            "Multiethnic embrace strong separatism removal",
            matching_state_scopes(
                multiethnic_reward,
                nested_scalars=(
                    ("remove_dynamic_modifier", "modifier", "chinese_separatism"),
                ),
            ),
            MANCHURIA_STATE_IDS,
        ),
        (
            "Multiethnic embrace weakened separatism",
            matching_state_scopes(
                multiethnic_reward,
                nested_scalars=(
                    (
                        "add_dynamic_modifier",
                        "modifier",
                        "weakened_chinese_separatism",
                    ),
                ),
            ),
            MANCHURIA_STATE_IDS,
        ),
        (
            "Korean dream weakened separatism removal",
            matching_state_scopes(
                korean_dream_reward,
                nested_scalars=(
                    (
                        "remove_dynamic_modifier",
                        "modifier",
                        "weakened_chinese_separatism",
                    ),
                ),
            ),
            MANCHURIA_STATE_IDS,
        ),
        (
            "Teaching Korean strong separatism removal",
            matching_state_scopes(
                teaching_reward,
                nested_scalars=(
                    ("remove_dynamic_modifier", "modifier", "chinese_separatism"),
                ),
            ),
            MANCHURIA_STATE_IDS,
        ),
        (
            "Teaching Korean weakened separatism",
            matching_state_scopes(
                teaching_reward,
                nested_scalars=(
                    (
                        "add_dynamic_modifier",
                        "modifier",
                        "weakened_chinese_separatism",
                    ),
                ),
            ),
            MANCHURIA_STATE_IDS,
        ),
    )
    for label, values, expected in checks:
        require_state_set(result, label, values, expected)

    for path in iter_script_files():
        text = read_utf8(path)
        for state_id, name_key in state_scope_scalar_uses(text, "set_state_name"):
            if state_id not in RT56_MANCHURIA_SPLIT_STATE_IDS:
                continue
            result.error(
                f"{relative(path)}: state {state_id} must retain its RT56 name; "
                f"found set_state_name={name_key}"
            )

    invented_key = re.compile(
        r"(?m)^[ \t]*STATE_KR_(?:941|942|943|944|945|946|947)"
        r"[A-Za-z0-9_]*[ \t]*:"
    )
    host_key_override = re.compile(
        r"(?m)^[ \t]*STATE_(?:941|942|943|944|945|946|947)[ \t]*:"
    )
    for path in sorted((ROOT / "localisation").rglob("*.yml")):
        text = read_utf8(path)
        for pattern in (invented_key, host_key_override):
            for match in pattern.finditer(text):
                result.error(
                    f"{relative(path)}:{line_number(text, match.start())}: "
                    "compat localisation must not replace an RT56 Manchuria split-state name"
                )

    if len(result.errors) == before:
        result.passed(
            "Manchuria acquisition paths: all 15 states have consistent transfer, "
            "control, core, separatism, and unit-cleanup coverage; wartime peace "
            "survives MAN subject loss, with state-scoped core cleanup, surviving-MAN "
            "white peace, and guarded surviving-subject annex; RT56 names retained"
        )


def check_manchuria_state_coverage(result: Validation) -> None:
    try:
        _check_manchuria_state_coverage(result)
    except (OSError, UnicodeError, ValueError) as exc:
        result.error(f"Manchuria acquisition coverage: inspection failed ({exc})")


