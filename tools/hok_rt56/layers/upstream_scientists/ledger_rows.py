#20261203_kpopmodder: Preserve upstream_scientists ledger rows in the legacy public namespace.
def ledger_bytes(previous: bytes) -> bytes:
    outputs, config = build_outputs(), lock()
    if any((ROOT / name).read_bytes() != data for name, data in outputs.items()):
        raise ValueError("scientist ledger/runtime mismatch")
    reader = csv.DictReader(io.StringIO(previous.decode("utf-8"), newline=""))
    fields = reader.fieldnames
    if not fields or not {"source_path", "output_path", "output_sha256", "integration_class", "reason", "status"} <= set(fields):
        raise ValueError("scientist ledger schema drift")
    lines, start, seen = previous.splitlines(keepends=True), reader.line_num, set()
    chunks = [b"".join(lines[:start])]

    def encoded(row: dict) -> bytes:
        stream = io.StringIO(newline="")
        csv.DictWriter(stream, fieldnames=fields, lineterminator="\n").writerow(row)
        return stream.getvalue().encode("utf-8")

    def provenance(name: str) -> str:
        if name in OPERATIVE_ADDITIONS:
            record = operative_manifest()["sources"][name]
            return ("2026-11-12 Korean operative portraits: tools/hok_scientist_update_lock.json"
                    "; source_kind=reviewed-working-tree-snapshot; donor_head=" + config["operative_update"]["source_commit"]
                    + "; source_snapshot=docs/upstream/hok-operative-portraits-20261112/" + record["snapshot"]
                    + "; source_sha256=" + record["sha256"] + "; original HOK authorship retained")
        source_name = NAMES_SOURCE if name == NAMES else name
        record = manifest()["sources"][source_name]
        return ("2026-11-12 Korean scientist portraits and selected random-name exclusion: tools/hok_scientist_update_lock.json"
                "; source_kind=reviewed-working-tree-snapshot; donor_head=" + config["source_commit"]
                + "; source_snapshot=docs/upstream/hok-scientist-update-20261112/" + record["snapshot"]
                + "; source_sha256=" + record["sha256"] + "; original HOK authorship retained")

    def name_followup_suffix() -> str:
        source = name_exclusions_manifest()["sources"][NAMES_SOURCE]
        return ("; 2026-11-12 additional Korean name exclusions: tools/hok_scientist_update_lock.json"
                "; source_snapshot=docs/upstream/hok-scientist-name-exclusions-20261112/" + source["snapshot"]
                + "; source_sha256=" + source["sha256"] + "; intermediate_output_sha256="
                + config["name_exclusions"]["intermediate_output_sha256"]
                + "; removed_male_names=15; removed_female_names=5; final_name_counts=56/11/14")

    def operative_suffix() -> str:
        source = operative_manifest()["sources"][PORTRAITS]
        return ("; 2026-11-12 Korean operative portrait extension: tools/hok_scientist_update_lock.json"
                "; source_snapshot=docs/upstream/hok-operative-portraits-20261112/" + source["snapshot"]
                + "; source_sha256=" + source["sha256"] + "; previous_scientist_portrait_sha256="
                + config["operative_update"]["previous_portrait_sha256"] + "; scientist and original HOK authorship retained")

    def addition(name: str) -> dict:
        source = (operative_manifest() if name in OPERATIVE_ADDITIONS else manifest())["sources"][name]
        source_config = config["operative_update"] if name in OPERATIVE_ADDITIONS else config
        record = config["outputs"][name]
        row = {field: "" for field in fields}
        row.update(source_path=name, output_path=name, integration_class=record["classification"],
                   status="SHIPPED", exact_path_rt56_collision="no", output_sha256=record["sha256"],
                   donor_sha256=source["sha256"], donor_source_sha256=source["sha256"],
                   donor_source_commit=source_config["source_commit"], donor_source_checkout=source_config["source_kind"],
                   reason=provenance(name))
        if name.endswith(".dds"):
            row.update(artwork_source_kind="upstream-AI-generated-fictional-portrait",
                       artwork_source_base_commit=source_config["source_commit"], artwork_source_sha256=source["sha256"])
            row["reason"] += "; upstream AI-generated artwork reused byte-exactly; donor generation provenance retained in capsule documents"
            if name in OPERATIVE_ADDITIONS:
                row["artwork_source_kind"] = "upstream-AI-edited-fictional-operative-portrait"
                row["reason"] += "; current black-fedora and opaque-gray revision; donor initial generation and later image-editing provenance retained"
        return row

    for row in reader:
        raw, start = b"".join(lines[start:reader.line_num]), reader.line_num
        name = row["output_path"]
        if name not in PATHS:
            chunks.append(raw)
            continue
        if name in seen:
            raise ValueError(f"duplicate scientist ledger output: {name}")
        seen.add(name)
        if name not in OLD:
            if row != addition(name):
                raise ValueError(f"scientist addition ledger drift: {name}")
        else:
            record = config["outputs"][name]
            source_name = NAMES_SOURCE if name == NAMES else name
            suffix = "; " + provenance(name) + "; previous_output_sha256=" + record["previous_sha256"]
            if row["source_path"] != source_name or row["integration_class"] != record["classification"]:
                raise ValueError(f"scientist ledger ownership drift: {name}")
            if name == NAMES:
                followup = name_followup_suffix()
                if row["output_sha256"] == record["sha256"] and row["reason"].endswith(suffix + followup):
                    chunks.append(raw)
                    continue
                intermediate = config["name_exclusions"]["intermediate_output_sha256"]
                if row["output_sha256"] == intermediate and row["reason"].endswith(suffix):
                    row["reason"] += followup
                elif row["output_sha256"] == record["previous_sha256"] and suffix not in row["reason"]:
                    row["reason"] += suffix + followup
                else:
                    raise ValueError("additional Korean name ledger predecessor drift")
                row["output_sha256"] = record["sha256"]
                raw = encoded(row)
            else:
                followup = operative_suffix()
                if row["output_sha256"] == record["sha256"] and row["reason"].endswith(suffix + followup):
                    chunks.append(raw)
                    continue
                intermediate = config["operative_update"]["previous_portrait_sha256"]
                if row["output_sha256"] == intermediate and row["reason"].endswith(suffix):
                    row["reason"] += followup
                elif row["output_sha256"] == record["previous_sha256"] and suffix not in row["reason"]:
                    row["reason"] += suffix + followup
                else:
                    raise ValueError("operative portrait ledger predecessor drift")
                row["output_sha256"] = record["sha256"]
                raw = encoded(row)
        chunks.append(raw)
    if not OLD <= seen:
        raise ValueError("scientist ledger missing existing outputs")
    for name in sorted(PATHS - seen):
        chunks.append(encoded(addition(name)))
    return b"".join(chunks)


