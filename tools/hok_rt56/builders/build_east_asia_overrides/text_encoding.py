#20261203_kpopmodder: Preserve build_east_asia_overrides text encoding in the legacy public namespace.
def read_text(path: Path) -> tuple[str, TextFormat]:
    raw = path.read_bytes()
    bom = raw.startswith(b"\xef\xbb\xbf")
    body = raw[3:] if bom else raw
    text = body.decode("utf-8")
    crlf = text.count("\r\n")
    bare_lf = len(re.findall(r"(?<!\r)\n", text))
    if crlf and bare_lf:
        raise BuildError(f"mixed line endings in pinned source: {path}")
    newline = "\r\n" if crlf else "\n"
    final_newline = text.endswith(("\n", "\r"))
    return text.replace("\r\n", "\n"), TextFormat(newline, bom, final_newline)


def encode_text(text: str, fmt: TextFormat) -> bytes:
    normalized = text.replace("\r\n", "\n")
    if fmt.final_newline and not normalized.endswith("\n"):
        normalized += "\n"
    if not fmt.final_newline:
        normalized = normalized.rstrip("\n")
    body = normalized.replace("\n", fmt.newline).encode("utf-8")
    return (b"\xef\xbb\xbf" if fmt.bom else b"") + body


