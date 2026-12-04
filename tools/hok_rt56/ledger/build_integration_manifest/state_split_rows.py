#20261203_kpopmodder: Preserve build_integration_manifest state split rows in the legacy public namespace.
def state_split_baseline() -> tuple[bytes, list[str], list[dict[str, str]], list[bytes]]:
    from korean_state_split import SNAPSHOT, lock
    data = (SNAPSHOT / "ledger_before.csv").read_bytes()
    config = lock()
    recorded = config.get("ledger_before_sha256", STATE_SPLIT_LEDGER_SHA256)
    if recorded != STATE_SPLIT_LEDGER_SHA256 or hashlib.sha256(data).hexdigest().upper() != STATE_SPLIT_LEDGER_SHA256:
        raise ValueError("state-split historical ledger baseline drift")
    reader = csv.DictReader(io.StringIO(data.decode("utf-8"), newline=""))
    fields = reader.fieldnames
    if fields is None or len(fields) != 49:
        raise ValueError("state-split ledger requires the reviewed 49-column schema")
    lines = data.splitlines(keepends=True)
    start = reader.line_num
    raw_rows: list[bytes] = []
    rows: list[dict[str, str]] = []
    for row in reader:
        rows.append(row)
        raw_rows.append(b"".join(lines[start:reader.line_num]))
        start = reader.line_num
    if len(rows) != 1511 or len({r["source_path"] for r in rows}) != len(rows):
        raise ValueError("state-split historical ledger inventory drift")
    return b"".join(lines[:1]), fields, rows, raw_rows


def update_state_split_rows(rows: list[dict[str, str]], *, output_root: Path = REPO_ROOT) -> Counter[str]:
    """Apply only hash-pinned final output records, preserving older donor history."""
    from korean_state_split import LOCK_PATH, SNAPSHOT, lock, sha, verify_inputs
    if not LOCK_PATH.exists():
        return Counter()
    config = lock()
    outputs = config.get("outputs", {})
    if not outputs:
        raise ValueError("state-split ledger has no reviewed final outputs")
    verify_inputs()
    source_paths = {r["source_path"] for r in rows}
    if len(source_paths) != len(rows):
        raise ValueError("state-split ledger requires unique source paths")
    counts: Counter[str] = Counter()
    for relative, record in sorted(outputs.items()):
        digest = record["sha256"]
        actual_path = output_root / relative
        #20261108_kpopmodder: Check the unchanged split ancestor only after exact verification of the new content bytes.
        from upstream_content_update import historical_bytes as content_historical
        from rt56_host_update import historical_bytes as host_historical
        #20261109_kpopmodder: Prove the bounded review revision before checking the unchanged split ledger ancestor.
        from review_followup import historical_bytes as review_historical
        if not actual_path.is_file() or sha(content_historical(relative,host_historical(relative,review_historical(relative,actual_path.read_bytes())))) != digest:
            raise ValueError(f"state-split ledger final output drift: {relative}")
        source = record["source_path"]
        source_hash = record["source_sha256"]
        classification = record["classification"]
        if classification not in {"ADD", "ASSET_COPY", "OVERRIDE", "BINARY_MERGE", "THREE_WAY_MERGE"}:
            raise ValueError(f"state-split ledger has invalid classification: {relative}")
        matches = [r for r in rows if relative in r["output_path"].split(" | ")]
        if not matches:
            matches = [r for r in rows if r["source_path"] == source]
        if len(matches) > 1:
            raise ValueError(f"state-split output has ambiguous ledger ownership: {relative}")
        previous = record.get("previous_sha256") or ""
        host_hash = record.get("host_base_sha256") or ""
        host_provider = ""
        if host_hash:
            if (RT56_ROOT / relative).is_file() and sha256(RT56_ROOT / relative) == host_hash:
                host_provider = "RT56"
            elif (VANILLA_ROOT / relative).is_file() and sha256(VANILLA_ROOT / relative) == host_hash:
                host_provider = "vanilla"
            else:
                from rt56_host_update import approved_input_transition
                if (RT56_ROOT / relative).is_file() and approved_input_transition('RT56',relative,host_hash,sha256(RT56_ROOT / relative)):
                    host_provider = "RT56"
                else:
                    raise ValueError(f"state-split current host base is not its pinned physical file: {relative}")
        if matches:
            row = matches[0]
            old_class = row["integration_class"]
            old_hash = row["output_sha256"]
            if row["output_path"] != relative or old_hash not in {previous, digest}:
                raise ValueError(f"state-split ledger lost its exact prior output: {relative}")
            old_host = row["rt56_base_sha256"]
            row["reason"] = row["reason"].split(STATE_SPLIT_REASON, 1)[0]
            row.update({"integration_class": classification, "output_sha256": digest,
                        "status": "GENERATED" if classification in {"THREE_WAY_MERGE", "BINARY_MERGE"} else "SHIPPED"})
            if host_provider == "RT56":
                row["rt56_base_sha256"] = host_hash
            if old_class != classification:
                counts[old_class] -= 1
                counts[classification] += 1
        else:
            if source in source_paths:
                raise ValueError(f"state-split new ledger row duplicates a historical source: {source}")
            source_record = config["sources"].get(source)
            is_donor = source_record is not None
            if is_donor and source_record["after_sha256"] != source_hash:
                raise ValueError(f"state-split donor provenance mismatch: {relative}")
            row = {"source_path": source, "output_path": relative, "integration_class": classification,
                   "status": "GENERATED" if classification in {"THREE_WAY_MERGE", "BINARY_MERGE"} else "SHIPPED",
                   "exact_path_rt56_collision": "yes" if (RT56_ROOT / relative).is_file() else "no",
                   "reason": "Korean state-split integration" if is_donor else "Existing RT56 integration output; provenance indexed with the Korean state split",
                   "donor_sha256": source_hash if is_donor else "", "output_sha256": digest,
                   "donor_source_commit": config["source_commit"] if is_donor else "", "donor_source_blob": "",
                   "donor_source_sha256": source_hash if is_donor else "",
                   "donor_source_checkout": "reviewed-working-tree-snapshot" if is_donor else "",
                   "rt56_base_sha256": host_hash if host_provider == "RT56" else ""}
            rows.append(row)
            source_paths.add(source)
            counts[classification] += 1
            old_host = ""
        provenance = [f"lock=tools/hok_state_split_lock.json", f"source_base={config['source_commit']}+working-tree",
                      f"source_path={source}", f"source_sha256={source_hash}", f"previous_output_sha256={previous}",
                      f"class={classification}"]
        if record.get("source_kind") == "bounded-existing-port-presentation-fix":
            #20261107_kpopmodder: Attribute port-only tooltip edits to their frozen port ancestor, not a donor working-tree delta.
            provenance[1] = f"source_base={config['compatibility_base_commit']}"
            provenance.extend(("source_kind=bounded-existing-port-presentation-fix",
                               f"source_snapshot=docs/upstream/hok-state-split-20261107/compat_before/{source}"))
        if source in config["sources"]:
            provenance.append(f"source_snapshot=docs/upstream/hok-state-split-20261107/runtime/{source}")
        if old_host:
            provenance.append(f"previous_rt56_base_sha256={old_host}")
        if host_hash:
            provenance.extend((f"current_host_provider={host_provider}", f"current_host_sha256={host_hash}"))
        if record.get("host_intermediate_sha256"):
            provenance.append(f"host_intermediate_sha256={record['host_intermediate_sha256']}")
        if previous and not matches:
            provenance.append("existing_runtime_output_newly_indexed=yes")
        row["reason"] += STATE_SPLIT_REASON + "; ".join(provenance)
    return counts


def build_state_split_csv(*, output_root: Path = REPO_ROOT) -> bytes:
    """Keep every unaffected CSV row byte-identical to the frozen pre-split source."""
    header, fields, baseline, raw_rows = state_split_baseline()
    rows = [dict(row) for row in baseline]
    update_state_split_rows(rows, output_root=output_root)
    chunks = [header]
    for index, row in enumerate(rows):
        if index < len(baseline) and row == baseline[index]:
            chunks.append(raw_rows[index])
            continue
        stream = io.StringIO(newline="")
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
        writer.writerow(row)
        chunks.append(stream.getvalue().encode("utf-8"))
    #20261108_kpopmodder: Preserve the prior ledger and append the independently pinned November provenance.
    from upstream_content_update import ledger_bytes as content_ledger_bytes
    from rt56_host_update import ledger_bytes as host_ledger_bytes
    #20261109_kpopmodder: Keep scoped ledger regeneration on the same terminal review contract as the full builder.
    from review_followup import ledger_bytes as review_ledger_bytes
    #20261109_kpopmodder: Scoped rebuilds retain the same final English terminology hashes and attribution.
    from english_terminology import ledger_bytes as terminology_ledger_bytes
    #20261110_kpopmodder: Scoped rebuilds retain the same terminal industry hashes and attribution as the full builder.
    from upstream_industry_update import ledger_bytes as industry_ledger_bytes
    #20261110_kpopmodder: Refresh the historical AGENTS fingerprint before enforcing the exact equipment-ledger predecessor.
    from korean_equipment_localisation import ledger_bytes as equipment_ledger_bytes
    #20261111_kpopmodder: Scoped rebuilds retain the same terminal nuclear reward provenance as full builds.
    from upstream_industry_update import fission_ledger_bytes
    #20261111_kpopmodder: Scoped ledger regeneration retains the same final bilateral-defense provenance.
    from upstream_us_defense import ledger_bytes as defense_ledger_bytes
    final = defense_ledger_bytes(fission_ledger_bytes(equipment_ledger_bytes(build_documentation_csv(industry_ledger_bytes(terminology_ledger_bytes(review_ledger_bytes(host_ledger_bytes(content_ledger_bytes(b"".join(chunks))))))))))
    #20261112_kpopmodder: Scoped regeneration retains the same final city-news provenance as full builds.
    from upstream_capture_news import ledger_bytes as capture_ledger_bytes
    #20261112_kpopmodder: Keep scoped regeneration on the same selected scientist provenance as the full builder.
    from upstream_scientists import ledger_bytes as scientist_ledger_bytes
    #20261114_kpopmodder: Keep scoped regeneration on the same terminal commander provenance as full builds.
    from upstream_commanders import ledger_bytes as commander_ledger_bytes
    #20261120_kpopmodder: Keep scoped manifests on the same terminal democratic provenance as full generation.
    from upstream_democratic_support import ledger_bytes as democratic_ledger_bytes
    return democratic_ledger_bytes(commander_ledger_bytes(scientist_ledger_bytes(capture_ledger_bytes(final))))


