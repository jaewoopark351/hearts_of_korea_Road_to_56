#20261203_kpopmodder: Preserve build_korean_focus_update icon references in the legacy public namespace.
def apply_icon_references(relative: Path, data: bytes) -> bytes:
    # [2026-09-22]_kpopmodder: Apply only the reviewed artwork fields after all existing gameplay migrations.
    manifest = json.loads(read_icon_source(ICON_MANIFEST).decode("utf-8-sig"))
    newline = b"\r\n" if b"\r\n" in data else b"\n"
    for group, field in (("focuses", "icon"), ("ideas", "picture")):
        for entry in manifest[group]:
            if entry["source_file"] != relative.as_posix():
                continue
            identifier = re.escape(entry["id"].encode())
            head = rb"id[ \t]*=[ \t]*" + identifier if group == "focuses" else identifier + rb"[ \t]*=[ \t]*\{"
            prefix_lines = rb"(?:[ \t]{3,}[^\r\n]*\r?\n)*?" if group == "ideas" else rb""
            pattern = rb"(?m)(^[ \t]*" + head + rb"[ \t]*\r?\n" + prefix_lines + rb")([ \t]*)" + field.encode() + rb"[ \t]*=[ \t]*" + re.escape(entry["previous_reference"].encode()) + rb"(?=[ \t]*\r?$)"
            match = re.search(pattern, data)
            if match is None or len(list(re.finditer(pattern, data))) != 1:
                raise ValueError(f"expected one original artwork field: {relative}/{entry['id']}")
            source = read_icon_source(relative)
            donor_pattern = rb"(?m)^[ \t]*" + head + rb"[ \t]*\r?\n" + prefix_lines + rb"(?:[ \t]*#[^\r\n]*\r?\n)*[ \t]*" + field.encode() + rb"[ \t]*=[ \t]*" + re.escape(entry["new_reference"].encode()) + rb"[ \t]*\r?$"
            if len(list(re.finditer(donor_pattern, source))) != 1:
                raise ValueError(f"reviewed donor reference missing: {relative}/{entry['id']}")
            replacement = (match[1] + match[2] + b"# [2026-09-22]_kpopmodder: Import the reviewed HOK policy icon." + newline
                           + match[2] + field.encode() + b" = " + entry["new_reference"].encode())
            data = data[:match.start()] + replacement + data[match.end():]
    return data


