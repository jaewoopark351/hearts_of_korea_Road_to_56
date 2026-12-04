#20261203_kpopmodder: Preserve check_korean_focus_update condition evaluation in the legacy public namespace.
def evaluate(block: Block, context: dict, mode: str = "AND") -> bool:
    values = []
    for entry in block:
        key, value = entry.key, entry.value
        if isinstance(value, tuple):
            if key in ("AND", "OR", "NOT"):
                result = evaluate(value, context, "OR" if key == "OR" else "AND")
                values.append(not result if key == "NOT" else result)
            elif key == "has_game_rule":
                require(scalar(value, "rule") == "KOR_AI_BEHAVIOR", "unexpected AI game rule")
                values.append(context["rule"] == scalar(value, "option"))
            elif key.isdigit():
                values.append(evaluate(value, context["states"][int(key)]))
            elif key == "free_building_slots":
                require(scalar(value, "include_locked") == "yes", "building-space locked-slot contract")
                threshold = next(item for item in value if item.key == "size")
                require(threshold.op == ">", "unsupported building-space operator")
                values.append(context["slots"].get(scalar(value, "building"), 0) > int(threshold.value))
            else:
                raise ValueError(f"unsupported Boolean block {key}")
        elif key == "has_completed_focus":
            values.append(value in context["completed"])
        elif key == "has_global_flag":
            values.append(value in context["flags"])
        elif key == "num_of_civilian_factories_available_for_projects":
            require(entry.op == ">", "unsupported project-factory operator")
            values.append(context["civilian_factories"] > int(value))
        else:
            require(key in context, f"unsupported Boolean predicate {key}")
            values.append(str(context[key]) == value)
    return any(values) if mode == "OR" else all(values)


