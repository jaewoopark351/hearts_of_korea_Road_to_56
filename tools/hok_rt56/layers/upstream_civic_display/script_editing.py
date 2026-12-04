#20261203_kpopmodder: Preserve upstream_civic_display script editing in the legacy public namespace.
def _text(data: bytes) -> str:
    return data.decode("utf-8").replace("\r\n", "\n")


def _encode(text: str, template: bytes) -> bytes:
    newline = "\r\n" if b"\r\n" in template else "\n"
    return text.replace("\n", newline).encode("utf-8")


def _rows(text: str) -> dict[str, str]:
    matches = _ROW.findall(text)
    result = dict(matches)
    if len(result) != len(matches):
        raise ValueError("duplicate civic localisation keys")
    return result


def _note(text: str, note: str, count: int) -> str:
    pattern = re.compile(r"(?m)^[ \t]*" + re.escape(note) + r"\n")
    text, removed = pattern.subn("", text)
    if removed != count:
        raise ValueError(f"civic source note count differs: {removed} != {count}")
    return text


