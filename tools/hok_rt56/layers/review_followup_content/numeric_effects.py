#20261203_kpopmodder: Preserve review_followup_content numeric effects in the legacy public namespace.
def _newline(data: bytes) -> bytes:
    if b"\r\n" in data:
        remainder = data.replace(b"\r\n", b"")
        if b"\r" in remainder or b"\n" in remainder:
            raise ValueError("mixed line endings in civic follow-up input")
        return b"\r\n"
    if b"\r" in data:
        raise ValueError("unsupported line ending in civic follow-up input")
    return b"\n"


def _effects(data: bytes, newline: bytes) -> bytes:
    if _NOTE.encode() in data:
        raise ValueError("legacy civic numeric display repair already present")
    result = data
    for before, changes in _HUNKS:
        after = before
        for variable, value, tooltip in changes:
            old = f"add_to_variable = {{ {variable} = {value} }}"
            new = f"add_to_variable = {{ {variable} = {value} tooltip = {tooltip} }}"
            if after.count(old) != 1:
                raise ValueError("legacy civic display hunk is not unique")
            after = after.replace(old, new, 1)
        after = after.replace("\t\tadd_to_variable", "\t\t" + _NOTE + "\n\t\tadd_to_variable", 1)
        old_bytes = before.replace("\n", newline.decode()).encode("utf-8")
        new_bytes = after.replace("\n", newline.decode()).encode("utf-8")
        if result.count(old_bytes) != 1:
            raise ValueError("legacy civic helper differs from the reviewed guarded input")
        result = result.replace(old_bytes, new_bytes, 1)
    return result


