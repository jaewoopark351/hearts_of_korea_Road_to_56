#20261203_kpopmodder: Preserve build_integration_manifest prospecting rows in the legacy public namespace.
def update_prospecting_rows(rows: list[dict[str, str]]) -> Counter[str]:
    verify_prospecting_snapshot()
    lock = prospecting_lock()
    for group, root in (("host_files", RT56_ROOT), ("vanilla_files", VANILLA_ROOT)):
        for relative, digest in lock[group].items():
            actual = sha256(root / relative)
            if actual != digest:
                #20261108_kpopmodder: Inherit the audited current host's three unchanged-purpose shared labels without altering old prospecting pins.
                from rt56_host_update import approved_input_transition
                inherited_locale = (group == "host_files"
                    and relative == "localisation/english/wtt_decisions_l_english.yml"
                    and approved_input_transition("RT56", relative, digest, actual))
                if not inherited_locale:
                    raise ValueError(f"prospecting {group} drift: {relative}")

    indexed = {row["source_path"]: row for row in rows}
    if len(indexed) != len(rows):
        raise ValueError("prospecting ledger requires unique source paths")
    focus = indexed[SECOND_WAVE_FOCUS_PATH]
    current_focus = pre_state_split_bytes(SECOND_WAVE_FOCUS_PATH, (REPO_ROOT / SECOND_WAVE_FOCUS_PATH).read_bytes())
    focus_lock = lock["focus"]
    if (focus["output_path"] != SECOND_WAVE_FOCUS_PATH
            or focus["output_sha256"] not in {focus_lock["previous_output_sha256"], focus_lock["output_sha256"]}
            or apply_prospecting_focus(remove_prospecting_focus(current_focus)) != current_focus):
        raise ValueError("prospecting ledger lost the reviewed preceding focus or notice")
    focus["output_sha256"] = focus_lock["output_sha256"]
    focus_reason = "; 2026-11-07 prospecting: Pohang decision notice only (tools/hok_resource_prospecting_lock.json)"
    if not focus["reason"].endswith(focus_reason):
        focus["reason"] += focus_reason

    audio = indexed[PROSPECTING_AUDIO]
    audio_lock = lock["audio"]
    if (audio["integration_class"] != "ASSET_COPY" or audio["output_path"] != PROSPECTING_AUDIO
            or audio["output_sha256"] not in {audio_lock["previous_output_sha256"], audio_lock["sha256"]}
            or (RT56_ROOT / PROSPECTING_AUDIO).exists()
            or (REPO_ROOT / PROSPECTING_AUDIO).read_bytes() != read_prospecting_audio()):
        raise ValueError("prospecting ledger lost the reviewed Sinarirang source or asset ownership")
    if audio["output_sha256"] == audio_lock["previous_output_sha256"]:
        audio["previous_source_commit"] = audio["donor_source_commit"]
        audio["previous_source_sha256"] = audio["donor_source_sha256"]
    audio.update({
        "reason": "HOK Sinarirang 44.1 kHz donor replacement; original track registration retained",
        "output_sha256": audio_lock["sha256"], "donor_sha256": audio_lock["sha256"],
        "donor_source_sha256": audio_lock["sha256"], "donor_source_commit": audio_lock["source_commit"],
        "donor_source_blob": audio_lock["source_blob"], "donor_source_checkout": "immutable-git-objects",
    })

    counts: Counter[str] = Counter()
    for path, data in prospecting_additions().items():
        relative = path.as_posix()
        if (RT56_ROOT / path).exists() or (VANILLA_ROOT / path).exists() or pre_state_split_bytes(relative, (REPO_ROOT / path).read_bytes()) != data:
            raise ValueError(f"prospecting runtime output drift or path collision: {relative}")
        record = lock["additions"][relative]
        classification = "ASSET_COPY" if path.suffix == ".dds" else "ADD"
        row = {
            "source_path": relative, "integration_class": classification, "status": "SHIPPED",
            "exact_path_rt56_collision": "no", "output_path": relative,
            "reason": "HOK Gangwon and Pohang prospecting; reviewed source and RT56 merge in tools/hok_resource_prospecting_lock.json",
            "donor_sha256": record["sha256"], "output_sha256": record["output_sha256"],
            "donor_source_sha256": record["sha256"], "donor_source_checkout": "raw-working-tree",
        }
        if relative in indexed:
            if any(indexed[relative].get(key) != value for key, value in row.items()):
                raise ValueError(f"prospecting ledger row drift: {relative}")
        else:
            rows.append(row)
            counts[classification] += 1
    return counts


def build_prospecting_csv() -> bytes:
    #20261107_kpopmodder: Validate the old prospecting contract on frozen historical rows, then retain the exact final split ledger.
    from korean_state_split import LOCK_PATH, lock as state_split_lock
    if LOCK_PATH.exists() and state_split_lock().get("outputs"):
        _, _, baseline, _ = state_split_baseline()
        historical_rows = [dict(row) for row in baseline]
        update_prospecting_rows(historical_rows)
        if historical_rows != baseline:
            raise ValueError("prospecting contract changed the pinned pre-split ledger")
        return build_state_split_csv()
    reader = csv.DictReader(io.StringIO(OUTPUT.read_text(encoding="utf-8"), newline=""))
    rows = list(reader)
    update_prospecting_rows(rows)
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=reader.fieldnames, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return stream.getvalue().encode("utf-8")


#20261107_kpopmodder: Freeze the pre-split ledger instead of using the mutable target CSV as its own authority.
STATE_SPLIT_LEDGER_SHA256 = "3F124CD9CD99A3949F35E537562710DA4330D9AF3E38E2E351368B128091BAEE"
STATE_SPLIT_REASON = "; 2026-11-07 Korean state split: "


