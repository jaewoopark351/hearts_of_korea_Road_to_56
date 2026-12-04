#20261203_kpopmodder: Preserve build_integration_manifest documentation rows in the legacy public namespace.
def build_documentation_csv(current: bytes | None = None) -> bytes:
    #20261109_kpopmodder: Apply the same bounded AGENTS hash refresh to a generated ledger as to the existing one.
    current = OUTPUT.read_bytes() if current is None else current
    reader = csv.DictReader(io.StringIO(current.decode("utf-8"), newline=""))
    rows = list(reader)
    fieldnames = reader.fieldnames
    if fieldnames is None or not {"source_path", "output_path", "integration_class", "status", "exact_path_rt56_collision", "output_sha256"}.issubset(fieldnames):
        raise RuntimeError("documentation refresh requires the existing integration ledger schema")

    def serialize() -> bytes:
        stream = io.StringIO(newline="")
        writer = csv.DictWriter(stream, fieldnames=fieldnames, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
        return stream.getvalue().encode("utf-8")

    if serialize() != current:
        raise RuntimeError("documentation refresh refuses to reformat the existing ledger")
    matches = [row for row in rows if row["source_path"] == "AGENTS.md"]
    if len(matches) != 1:
        raise RuntimeError("documentation refresh requires exactly one AGENTS.md row")
    row = matches[0]
    output_path, output_hash, status = output_description("AGENTS.md", EXPLICIT["AGENTS.md"])
    if (row["output_path"] != output_path or row["status"] != status
            or row["integration_class"] != EXPLICIT["AGENTS.md"].integration_class
            or row["exact_path_rt56_collision"] != "no"
            or len(row["output_sha256"]) != 64
            or any(char not in "0123456789ABCDEF" for char in row["output_sha256"])):
        raise RuntimeError("documentation refresh cannot change the AGENTS.md classification")
    before_rows = [dict(item) for item in rows]
    row["output_sha256"] = output_hash
    for before, after in zip(before_rows, rows):
        for field in fieldnames:
            if before[field] != after[field] and not (
                    before["source_path"] == "AGENTS.md" and field == "output_sha256"):
                raise RuntimeError("documentation refresh changed an unrelated ledger cell")
    return serialize()


#20261107_kpopmodder: Allow the new scope to be verified when historical host pins block a full rebuild.
