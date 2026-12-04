#20261203_kpopmodder: Preserve build_integration_manifest runtime rows in the legacy public namespace.
def build_csv() -> tuple[bytes, Counter[str], int]:
    files = donor_files()
    previous_host_rows = historical_host_bases()
    if len(files) != EXPECTED_DONOR_FILES:
        raise RuntimeError(
            f"donor file count changed: expected {EXPECTED_DONOR_FILES}, got {len(files)}"
        )

    rows: list[dict[str, str]] = []
    counts: Counter[str] = Counter()
    collision_count = 0
    donor_relatives: set[str] = set()
    for source in files:
        relative = source.relative_to(HOK_ROOT).as_posix()
        donor_relatives.add(relative)
        rt_collision = (RT56_ROOT / relative).is_file()
        collision_count += int(rt_collision)
        rule = resolve_rule(relative, source.suffix, rt_collision)
        output_path, output_hash, status = output_description(relative, rule)
        # [2026-09-22]_kpopmodder: Tie every ledger row to the pinned Git object and its verified materialized bytes.
        donor_hash = sha256(source)
        provenance = source_record(relative)
        if str(provenance["sha256"]).upper() != donor_hash:
            raise RuntimeError(
                f"snapshot provenance hash mismatch: {relative}\n"
                f"  recorded {provenance['sha256']}\n  actual   {donor_hash}"
            )
        counts[rule.integration_class] += 1
        rows.append(
            {
                "source_path": relative,
                "integration_class": rule.integration_class,
                "status": status,
                "exact_path_rt56_collision": "yes" if rt_collision else "no",
                "output_path": output_path,
                "reason": rule.reason,
                "donor_sha256": donor_hash,
                "output_sha256": output_hash,
                "donor_source_commit": provenance["commit"],
                "donor_source_blob": provenance["blob"],
                "donor_source_sha256": provenance["sha256"],
                "donor_source_checkout": provenance["checkout"],
                "rt56_base_sha256": host_base_sha256(relative, rule, output_hash, previous_host_rows) if rt_collision else "",
            }
        )
        # [2026-09-23]_kpopmodder: Keep the merge ancestor while identifying the new tree's actual source.
        if relative == SECOND_WAVE_FOCUS_PATH:
            updated = second_wave_records()[relative]
            read_second_wave_source(relative)
            rows[-1].update({
                "previous_source_commit": provenance["commit"],
                "previous_source_sha256": donor_hash,
                "donor_sha256": updated["sha256"],
                "donor_source_commit": updated["commit"],
                "donor_source_blob": updated["blob"],
                "donor_source_sha256": updated["sha256"],
                "donor_source_checkout": updated["checkout"],
                "reason": "HOK be5fb40 한국 460중점; 기존 ID·15주 만주·부분동원 보존, 7개 기존 배치와 신규134 병합, ADR-0005 지역 대응",
            })
        # [2026-09-22]_kpopmodder: Keep artwork's uncommitted source distinct from the pinned gameplay commit.
        artwork = icon_lock()["reference_inputs"].get(relative)
        if artwork is not None and relative != SECOND_WAVE_FOCUS_PATH:
            read_icon_source(relative)
            rows[-1].update({
                "artwork_source_kind": icon_lock()["source_kind"],
                "artwork_source_base_commit": icon_lock()["base_commit"],
                "artwork_source_sha256": artwork["sha256"],
            })
            rows[-1]["reason"] += "; 2026-09-22 HOK icon/picture만 선택 이식 (tools/hok_icon_lock.json)"

    unknown_rules = sorted(set(EXPLICIT) - donor_relatives)
    if unknown_rules:
        raise RuntimeError(f"classification rules reference missing donor files: {unknown_rules}")
    if collision_count != EXPECTED_RT56_COLLISIONS:
        raise RuntimeError(
            f"RT56 collision baseline changed: expected {EXPECTED_RT56_COLLISIONS}, got {collision_count}"
        )

    # [2026-09-22]_kpopmodder: Classify the additional 89 textures and three registries with honest working-tree provenance.
    for relative, record in icon_lock()["runtime_assets"].items():
        if relative in donor_relatives or (RT56_ROOT / relative).exists():
            raise RuntimeError(f"unreviewed artwork path collision: {relative}")
        payload = read_icon_source(relative)
        if historical_output_bytes(relative) != payload:
            raise RuntimeError(f"artwork bytes differ from reviewed source: {relative}")
        classification = "ASSET_COPY" if relative.endswith(".dds") else "ADD"
        counts[classification] += 1
        rows.append({
            "source_path": relative,
            "integration_class": classification,
            "status": "SHIPPED",
            "exact_path_rt56_collision": "no",
            "output_path": relative,
            "reason": "HOK 한국 중점·국민정신 전용 이미지/registry; 원본 소재·가공 크레딧 보존",
            "donor_sha256": record["sha256"],
            "output_sha256": historical_output_sha256(relative),
            "donor_source_commit": "",
            "donor_source_blob": "",
            "donor_source_sha256": record["sha256"],
            "donor_source_checkout": "raw-working-tree",
            "artwork_source_kind": icon_lock()["source_kind"],
            "artwork_source_base_commit": icon_lock()["base_commit"],
            "artwork_source_sha256": record["sha256"],
        })

    # [2026-09-23]_kpopmodder: Verify and attribute the selected 288 additions independently of the historical donor tree.
    from build_korean_focus_update import build_all
    expected_outputs = {path: remove_english_translation(path, pre_shipbuilding_bytes(path, data))
                        for path, data in build_all().items()}
    if historical_output_bytes(SECOND_WAVE_FOCUS_PATH) != expected_outputs[Path(SECOND_WAVE_FOCUS_PATH)]:
        raise RuntimeError("second-wave focus output differs from the reviewed merge")
    for relative in SECOND_WAVE_RUNTIME_PATHS:
        if relative == SECOND_WAVE_FOCUS_PATH:
            continue
        if relative in donor_relatives or (RT56_ROOT / relative).exists():
            raise RuntimeError(f"unreviewed second-wave path collision: {relative}")
        record = second_wave_records()[relative]
        read_second_wave_source(relative)
        if historical_output_bytes(relative) != expected_outputs[Path(relative)]:
            raise RuntimeError(f"second-wave output differs from the reviewed merge: {relative}")
        classification = "ASSET_COPY" if relative.endswith(".dds") else "ADD"
        counts[classification] += 1
        rows.append({
            "source_path": relative,
            "integration_class": classification,
            "status": "SHIPPED",
            "exact_path_rt56_collision": "no",
            "output_path": relative,
            "reason": "HOK 한국 2차 확장 선택 이식; 지역 변환 ADR-0005, 공용 광택 vanilla, 원본 소재·가공 크레딧 보존",
            "donor_sha256": record["sha256"],
            "output_sha256": historical_output_sha256(relative),
            "donor_source_commit": record["commit"],
            "donor_source_blob": record["blob"],
            "donor_source_sha256": record["sha256"],
            "donor_source_checkout": record["checkout"],
        })
    if len(rows) != 1411:
        raise RuntimeError(f"unexpected combined integration inventory: {len(rows)}")

    #20260923_kpopmodder: Attribute the reviewed working-tree delta without mislabelling it as committed donor content.
    policy = policy_update_lock()
    for relative, record in policy["runtime_text"].items():
        matching = [row for row in rows if row["source_path"] == relative]
        if len(matching) != 1 or (RT56_ROOT / relative).exists():
            raise RuntimeError(f"unreviewed policy integration collision: {relative}")
        read_policy_source(relative)
        if historical_output_bytes(relative) != expected_outputs[Path(relative)]:
            raise RuntimeError(f"policy output differs from reviewed source merge: {relative}")
        row = matching[0]
        row.update({
            "previous_source_commit": row["donor_source_commit"],
            "previous_source_sha256": row["donor_source_sha256"],
            "donor_sha256": record["sha256"],
            "donor_source_commit": "",
            "donor_source_blob": "",
            "donor_source_sha256": record["sha256"],
            "donor_source_checkout": "reviewed-working-tree-delta",
        })
        row["reason"] += "; 2026-09-23 정책 변경: tools/hok_policy_update_lock.json, be5fb40 + 검토된 미커밋 변경; RT56 주 변환 유지"

    #20260926_kpopmodder: Attribute the committed localisation overlay while retaining its immediate source provenance.
    localisation = localisation_update_lock()
    if len(localisation["runtime_text"]) != 28:
        raise RuntimeError("unexpected localisation integration inventory")
    for relative, record in localisation["runtime_text"].items():
        matching = [row for row in rows if row["source_path"] == relative]
        if len(matching) != 1 or (RT56_ROOT / relative).exists():
            raise RuntimeError(f"unreviewed localisation integration collision: {relative}")
        row = matching[0]
        if row["integration_class"] != "ADD" or row["output_path"] != relative:
            raise RuntimeError(f"localisation overlay requires an existing ADD row: {relative}")
        read_localisation_source(relative)
        if historical_output_bytes(relative) != expected_outputs[Path(relative)]:
            raise RuntimeError(f"localisation output differs from reviewed source merge: {relative}")
        row.update({
            "previous_source_commit": row["donor_source_commit"],
            "previous_source_sha256": row["donor_source_sha256"],
            "donor_sha256": record["sha256"],
            "donor_source_commit": localisation["commit"],
            "donor_source_blob": record["blob"],
            "donor_source_sha256": record["sha256"],
            "donor_source_checkout": record["checkout"],
        })
        row["reason"] += "; 2026-09-26 HOK 8609d0b 현지화 갱신: tools/hok_localisation_update_lock.json; ADR-0005 지역 대응 유지"

    #20261003_kpopmodder: Attribute the frozen material-cycle delta and six additions without claiming a donor commit.
    material = material_cycle_lock()
    for group in ("runtime_text", "runtime_assets"):
        for relative, record in material[group].items():
            if (RT56_ROOT / relative).exists():
                raise RuntimeError(f"unreviewed material-cycle RT56 collision: {relative}")
            payload = read_material_cycle_source(relative)
            if relative in prose_update_lock()["runtime_text"]:
                if prose_update_lock()["runtime_text"][relative]["previous_output_sha256"] != hashlib.sha256(payload).hexdigest().upper():
                    raise RuntimeError(f"prose overlay lost its material-cycle source: {relative}")
            elif expected_outputs[Path(relative)] != payload:
                raise RuntimeError(f"material-cycle output differs from its frozen source: {relative}")
            if historical_output_bytes(relative) != expected_outputs[Path(relative)]:
                raise RuntimeError(f"material-cycle final output differs from its reviewed merge: {relative}")
            matching = [row for row in rows if row["source_path"] == relative]
            classification = "ASSET_COPY" if group == "runtime_assets" else "ADD"
            if "previous_output_sha256" in record:
                if len(matching) != 1 or matching[0]["integration_class"] != classification:
                    raise RuntimeError(f"material-cycle overlay requires its existing ADD row: {relative}")
                row = matching[0]
                row.update({
                    "previous_source_commit": row["donor_source_commit"],
                    "previous_source_sha256": row["donor_source_sha256"],
                })
            else:
                if matching or relative in donor_relatives:
                    raise RuntimeError(f"unreviewed material-cycle addition collision: {relative}")
                counts[classification] += 1
                row = {
                    "source_path": relative, "integration_class": classification,
                    "status": "SHIPPED", "exact_path_rt56_collision": "no",
                    "output_path": relative, "rt56_base_sha256": "",
                }
                rows.append(row)
            row.update({
                "donor_sha256": record["sha256"], "output_sha256": historical_output_sha256(relative),
                "donor_source_commit": "", "donor_source_blob": "",
                "donor_source_sha256": record["sha256"],
                "donor_source_checkout": material["source_kind"],
                "reason": "2026-10-03 원료 순환체계 I/II 강화·90일 반복 결정 선택 이식; tools/hok_material_cycle_lock.json의 8609d0b 이후 미커밋 원본 동결; 기존 중점·RT56 지도/공용 시스템 보존",
            })
            if group == "runtime_assets" or relative.startswith("interface/"):
                row.update({
                    "artwork_source_kind": material["source_kind"],
                    "artwork_source_base_commit": material["base_commit"],
                    "artwork_source_sha256": record["sha256"],
                })
    if len(rows) != 1417:
        raise RuntimeError(f"unexpected material-cycle integration inventory: {len(rows)}")

    #20261003_kpopmodder: Record the author's frozen prose separately from committed sources and retain ADR-0005.
    prose = prose_update_lock()
    for relative, record in prose["runtime_text"].items():
        matching = [row for row in rows if row["source_path"] == relative]
        if len(matching) != 1 or (RT56_ROOT / relative).exists():
            raise RuntimeError(f"unreviewed prose integration collision: {relative}")
        row = matching[0]
        if row["integration_class"] != "ADD" or row["output_path"] != relative:
            raise RuntimeError(f"prose overlay requires an existing ADD row: {relative}")
        read_prose_source(relative)
        if historical_output_bytes(relative) != expected_outputs[Path(relative)]:
            raise RuntimeError(f"prose output differs from its frozen source/geography merge: {relative}")
        row.update({
            "previous_source_commit": row["donor_source_commit"],
            "previous_source_sha256": row["donor_source_sha256"],
            "donor_sha256": record["sha256"],
            "output_sha256": historical_output_sha256(relative),
            "donor_source_commit": "", "donor_source_blob": "",
            "donor_source_sha256": record["sha256"],
            "donor_source_checkout": prose["source_kind"],
        })
        row["reason"] += "; 2026-10-03 국민정신·디시전·범주 설명 선택 이식: tools/hok_prose_update_lock.json, 43dbb38 이후 미커밋 원본 동결; 명칭·효과·기존 지역 안내 보존"

    #20261005_kpopmodder: Attribute only the committed decision-unlock notice without replacing the historical focus merge.
    tooltip = focus_tooltip_update_lock()
    relative = tooltip["path"]
    matching = [row for row in rows if row["source_path"] == relative]
    if (len(matching) != 1 or matching[0]["integration_class"] != "OVERRIDE"
            or matching[0]["output_path"] != relative):
        raise RuntimeError(f"focus tooltip overlay requires its existing merge row: {relative}")
    if (historical_output_bytes(relative) != expected_outputs[Path(relative)]
            or hashlib.sha256(remove_focus_prerequisite_update(remove_royal_update(relative, historical_civic_bytes(relative, historical_output_bytes(relative))))).hexdigest().upper() != tooltip["output_sha256"]):
        raise RuntimeError(f"focus tooltip output differs from its reviewed source merge: {relative}")
    row = matching[0]
    row.update({
        "donor_sha256": tooltip["source_sha256"],
        "output_sha256": tooltip["output_sha256"],
        "donor_source_commit": tooltip["source_commit"],
        "donor_source_blob": tooltip["blob"],
        "donor_source_sha256": tooltip["source_sha256"],
        "donor_source_checkout": tooltip["checkout"],
    })
    row["reason"] += "; 2026-10-05 HOK 062a602의 긴급 원료 순환 결정 해금 툴팁만 선택 이식; 기존 중점·RT56 지역 병합·실제 결정 조건 보존"

    #20261010_kpopmodder: Attribute the six selected prerequisite changes while retaining the unchanged RT56 Korean base.
    prerequisites = prerequisite_update_lock()
    if (relative != prerequisites["path"] or hashlib.sha256(remove_royal_update(relative, historical_civic_bytes(relative, historical_output_bytes(relative)))).hexdigest().upper() != prerequisites["output_sha256"]
            or row["rt56_base_sha256"] != prerequisites["rt56_base_sha256"]):
        raise RuntimeError("focus prerequisite output or Korean host base differs from its reviewed merge")
    row.update({
        "previous_source_commit": row["donor_source_commit"],
        "previous_source_sha256": row["donor_source_sha256"],
        "donor_sha256": prerequisites["source_sha256"],
        "output_sha256": prerequisites["output_sha256"],
        "donor_source_commit": prerequisites["source_commit"],
        "donor_source_blob": prerequisites["blob"],
        "donor_source_sha256": prerequisites["source_sha256"],
        "donor_source_checkout": prerequisites["checkout"],
    })
    row["reason"] += "; 2026-10-10 HOK af6fccf의 6개 중점 선행 조건만 선택 이식: 채굴 AND 연결 표시·진입 조건 5개 완화; 보상·좌표·AI·후속 조건·RT56 지역 병합 보존"

    #20261010_kpopmodder: Attribute the royal delta without discarding historical host hashes or earlier donor provenance.
    royal = royal_update_lock()
    for relative, record in royal["runtime_text"].items():
        matching = [entry for entry in rows if entry["source_path"] == relative]
        expected_class = "OVERRIDE" if record["kind"] == "focus" else "ADD"
        if (len(matching) != 1 or matching[0]["integration_class"] != expected_class
                or matching[0]["output_path"] != relative):
            raise RuntimeError(f"royal update requires its existing integration row: {relative}")
        entry = matching[0]
        if (historical_output_bytes(relative) != expected_outputs[Path(relative)]
                or hashlib.sha256(historical_civic_bytes(relative, historical_output_bytes(relative))).hexdigest().upper() != record["output_sha256"]):
            raise RuntimeError(f"royal output differs from its reviewed source merge: {relative}")
        remove_royal_update(relative, historical_civic_bytes(relative, historical_output_bytes(relative)))
        if record["kind"] == "focus" and entry["rt56_base_sha256"] != royal["rt56_base_sha256"]:
            raise RuntimeError("royal focus update changed the recorded Korean host base")
        if record["kind"] == "idea" and (RT56_ROOT / relative).exists():
            raise RuntimeError("royal spirit source now collides with RT56")
        entry.update({
            "previous_source_commit": entry["donor_source_commit"],
            "previous_source_sha256": entry["donor_source_sha256"],
            "donor_sha256": record["source_sha256"],
            "output_sha256": record["output_sha256"],
            "donor_source_commit": royal["source_commit"],
            "donor_source_blob": record["blob"],
            "donor_source_sha256": record["source_sha256"],
            "donor_source_checkout": record["checkout"],
        })
        entry["reason"] += "; 2026-10-10 HOK 4d8241e 왕정 선택 이식: A2/A3/A4·H2 추가 완료 검사 제거, H1 환제국 진입·4개 배치 이동, 연락망 I/II 형성 취소 제거; RT56 지역 조건·기존 보상·AI 보존; tools/hok_royal_update_lock.json"

    #20261012_kpopmodder: Attribute the civic module after preserving every historical host merge and source layer.
    civic = civic_update_lock()
    for group in ("runtime_text", "runtime_assets"):
        for relative, record in civic[group].items():
            payload = read_civic_source(relative)
            current = historical_output_bytes(relative)
            if current != expected_outputs[Path(relative)] or hashlib.sha256(current).hexdigest().upper() != record["output_sha256"]:
                raise RuntimeError(f"civic output differs from its reviewed source merge: {relative}")
            matching = [entry for entry in rows if entry["source_path"] == relative]
            if "previous_output_sha256" in record:
                if len(matching) != 1 or matching[0]["output_path"] != relative:
                    raise RuntimeError(f"civic overlay requires its existing integration row: {relative}")
                row = matching[0]
                historical_civic_bytes(relative, current)
                if relative == SECOND_WAVE_FOCUS_PATH and row["rt56_base_sha256"] != civic["rt56_base_sha256"]:
                    raise RuntimeError("civic focus overlay changed its reviewed Korean host base")
                row.update({"previous_source_commit": row["donor_source_commit"],
                            "previous_source_sha256": row["donor_source_sha256"]})
            else:
                if matching or relative in donor_relatives or (RT56_ROOT / relative).exists():
                    raise RuntimeError(f"unreviewed civic addition collision: {relative}")
                classification = "ASSET_COPY" if group == "runtime_assets" else "ADD"
                counts[classification] += 1
                row = {"source_path": relative, "integration_class": classification,
                       "status": "SHIPPED", "exact_path_rt56_collision": "no",
                       "output_path": relative, "rt56_base_sha256": ""}
                rows.append(row)
            row.update({"donor_sha256": record["sha256"], "output_sha256": hashlib.sha256(current).hexdigest().upper(),
                        "donor_source_commit": civic["source_commit"], "donor_source_blob": record["blob"],
                        "donor_source_sha256": record["sha256"], "donor_source_checkout": record["checkout"]})
            row["reason"] = row.get("reason", "") + "; 2026-10-12 HOK d4031aa 재벌·시민사회 13중점·영향력·결정·사건·패널 선택 이식; 구 협력 ID 등록·RT56 지역 병합 보존; tools/hok_civic_update_lock.json"
            if group == "runtime_assets" or relative.startswith("interface/"):
                row.update({"artwork_source_kind": civic["source_kind"],
                            "artwork_source_base_commit": civic["source_commit"],
                            "artwork_source_sha256": record["sha256"]})
    if len(rows) != 1446:
        raise RuntimeError(f"unexpected civic integration inventory: {len(rows)}")

    #20261020_kpopmodder: Attribute the English overlay without replacing any earlier HOK/RT56 provenance.
    translation = english_translation_lock()
    english_comments = english_comment_translation_lock()
    if (translation["source_commit"] != "6f501200f723245636ecf3b246e0d3e74c490422"
            or len(translation["runtime_text"]) != 36):
        raise RuntimeError("unexpected English translation integration inventory or source revision")
    for relative, record in translation["runtime_text"].items():
        matching = [row for row in rows if row["output_path"] == relative]
        if len(matching) != 1:
            raise RuntimeError(f"English translation requires its existing integration row: {relative}")
        current = pre_shipbuilding_bytes(relative, (REPO_ROOT / relative).read_bytes())
        previous = remove_english_translation(relative, current)
        previous_hash = hashlib.sha256(previous).hexdigest().upper()
        current_hash = hashlib.sha256(current).hexdigest().upper()
        if (previous_hash != record["previous_output_sha256"]
                or current_hash != english_comments.get(relative, record)["output_sha256"]):
            raise RuntimeError(f"English translation output differs from its reviewed overlay: {relative}")
        row = matching[0]
        if row["output_sha256"] != previous_hash:
            raise RuntimeError(f"English translation lost its earlier integration output: {relative}")
        row.update({
            "output_sha256": current_hash,
            "english_translation_source_commit": translation["source_commit"],
            "english_translation_source_relative": record["source_relative"],
            "english_translation_source_blob": record["source_blob"],
            "english_translation_source_sha256": record["source_sha256"],
            "english_translation_source_snapshot_path": record["snapshot_path"],
            "english_translation_previous_output_sha256": previous_hash,
            "english_translation_previous_snapshot_path": record["previous_snapshot_path"],
            "english_translation_classification": record["classification"],
            "english_translation_lock": "tools/hok_english_translation_lock.json",
        })
        row["reason"] += "; 2026-10-20 standard HOK British English translation 6f50120 selectively adapted to RT56 keys, geography and retained content; tools/hok_english_translation_lock.json; original translation and earlier HOK/RT56 provenance retained"

    #20261020_kpopmodder: Record nine frozen shipbuilding sources after every historical layer without replacing earlier provenance.
    shipbuilding = shipbuilding_update_lock()
    if (shipbuilding["source_commit"] != "d4031aaa0c1f85bb89b0e6ca21d041beade8bd26"
            or shipbuilding["source_kind"] != "reviewed-working-tree-snapshot"
            or len(shipbuilding["runtime_text"]) != 7
            or len(shipbuilding["runtime_assets"]) != 2):
        raise RuntimeError("unexpected emergency shipbuilding integration inventory or source baseline")
    modified = 0
    additions = 0
    for group in ("runtime_text", "runtime_assets"):
        for relative, record in shipbuilding[group].items():
            payload = read_shipbuilding_source(relative)
            if hashlib.sha256(payload).hexdigest().upper() != record["sha256"]:
                raise RuntimeError(f"shipbuilding frozen source hash differs from its lock: {relative}")
            current = remove_feature_update(relative, pre_state_split_bytes(relative, (REPO_ROOT / relative).read_bytes()))
            current_hash = hashlib.sha256(current).hexdigest().upper()
            if current_hash != record["output_sha256"]:
                raise RuntimeError(f"shipbuilding output differs from its reviewed merge: {relative}")
            matching = [entry for entry in rows if entry["source_path"] == relative]
            classification = record["classification"]
            if "previous_output_sha256" in record:
                modified += 1
                previous = remove_shipbuilding_update(relative, current)
                previous_hash = hashlib.sha256(previous).hexdigest().upper()
                if (len(matching) != 1 or matching[0]["output_path"] != relative
                        or matching[0]["integration_class"] != classification
                        or matching[0]["output_sha256"] != previous_hash
                        or previous_hash != record["previous_output_sha256"]):
                    raise RuntimeError(f"shipbuilding overlay lost its earlier integration row: {relative}")
                row = matching[0]
            else:
                additions += 1
                expected_class = "ASSET_COPY" if group == "runtime_assets" else "ADD"
                if (matching or relative in donor_relatives or (RT56_ROOT / relative).exists()
                        or classification != expected_class):
                    raise RuntimeError(f"unreviewed shipbuilding addition collision or classification: {relative}")
                counts[classification] += 1
                row = {
                    "source_path": relative, "integration_class": classification,
                    "status": "SHIPPED", "exact_path_rt56_collision": "no",
                    "output_path": relative, "rt56_base_sha256": "",
                    "donor_sha256": record["sha256"], "donor_source_commit": "",
                    "donor_source_blob": "", "donor_source_sha256": record["sha256"],
                    "donor_source_checkout": shipbuilding["source_kind"],
                    "reason": "HOK emergency shipbuilding addition; frozen uncommitted source and original asset credits retained",
                }
                rows.append(row)
            if classification == "ASSET_COPY" and current != payload:
                raise RuntimeError(f"shipbuilding ASSET_COPY changed its source bytes: {relative}")
            row.update({
                "output_sha256": current_hash,
                "shipbuilding_source_kind": shipbuilding["source_kind"],
                "shipbuilding_source_base_commit": shipbuilding["source_commit"],
                "shipbuilding_source_sha256": record["sha256"],
                "shipbuilding_source_snapshot_path": record["snapshot_path"],
                "shipbuilding_previous_output_sha256": record.get("previous_output_sha256", ""),
                "shipbuilding_classification": classification,
                "shipbuilding_lock": "tools/hok_shipbuilding_update_lock.json",
            })
            row["reason"] += "; 2026-10-20 HOK Vision 1950 repeatable emergency special shipbuilding decision, timed spirit and dedicated artwork selectively integrated; existing HOK/RT56 ownership and British English overlay retained"
            if relative.startswith("localisation/english/"):
                if current == payload:
                    raise RuntimeError("shipbuilding English output must translate the frozen Korean source")
                row["shipbuilding_english_reason"] = (
                    "Four new keys translated from the frozen Korean source into British English; "
                    "the existing 36-file/2743-key English translation overlay is preserved"
                )
                row["reason"] += "; new l_english values translated into British English from donor Korean text, with final output hash recorded separately from the raw source hash"
            if group == "runtime_assets" or relative.startswith("interface/"):
                row.update({
                    "artwork_source_kind": shipbuilding["source_kind"],
                    "artwork_source_base_commit": shipbuilding["source_commit"],
                    "artwork_source_sha256": record["sha256"],
                })
    if modified != 3 or additions != 6 or len(rows) != 1452:
        raise RuntimeError(f"unexpected shipbuilding integration totals: modified={modified} additions={additions} rows={len(rows)}")

    #20261031_kpopmodder: Append the immutable DLC-feature delta while retaining every prior source and host-base column.
    verify_feature_snapshot()
    feature = feature_update_lock()
    if feature["source_commit"] != "07de265c1e992abb6584bdfcdf140320188c07f9":
        raise RuntimeError("unreviewed Korean feature revision")
    feature_additions = 0
    for group in ("runtime_text", "runtime_assets"):
        for relative, record in feature[group].items():
            #20261101_kpopmodder: Attribute the unchanged feature ancestor before recording the separate placement-only overlay.
            current = remove_democratic_layout_update(relative, pre_state_split_bytes(relative, (REPO_ROOT / relative).read_bytes()))
            current_hash = hashlib.sha256(current).hexdigest().upper()
            if current_hash != record["output_sha256"].upper():
                raise RuntimeError(f"feature output differs from its reviewed merge: {relative}")
            matching = [entry for entry in rows if entry["source_path"] == relative]
            classification = record["classification"]
            if "previous_output_sha256" in record:
                previous_hash = hashlib.sha256(remove_feature_update(relative, current)).hexdigest().upper()
                if (len(matching) != 1 or matching[0]["output_path"] != relative
                        or classification != "THREE_WAY_MERGE"
                        or matching[0]["output_sha256"] != previous_hash
                        or previous_hash != record["previous_output_sha256"].upper()):
                    raise RuntimeError(f"feature overlay lost its preceding integration row: {relative}")
                row = matching[0]
            else:
                if matching or relative in donor_relatives or (RT56_ROOT / relative).exists():
                    raise RuntimeError(f"unreviewed feature addition collision: {relative}")
                expected_class = "ASSET_COPY" if group == "runtime_assets" else "ADD"
                if classification != expected_class:
                    raise RuntimeError(f"unreviewed feature addition classification: {relative}")
                feature_additions += 1
                counts[classification] += 1
                row = {
                    "source_path": relative, "integration_class": classification,
                    "status": "SHIPPED", "exact_path_rt56_collision": "no", "output_path": relative,
                    "rt56_base_sha256": "", "donor_sha256": record["sha256"],
                    "donor_source_commit": feature["source_commit"], "donor_source_blob": record["blob"],
                    "donor_source_sha256": record["sha256"], "donor_source_checkout": "immutable-git-objects",
                    "reason": "Selected HOK DLC features and civil nuclear research; original source and artwork attribution retained",
                }
                rows.append(row)
            if classification == "ASSET_COPY" and current_hash != record["sha256"].upper():
                raise RuntimeError(f"feature ASSET_COPY changed its source bytes: {relative}")
            row.update({
                "output_sha256": current_hash,
                "feature_source_commit": feature["source_commit"],
                "feature_source_blob": record["blob"], "feature_source_sha256": record["sha256"],
                "feature_source_snapshot_path": record["snapshot_path"],
                "feature_previous_output_sha256": record.get("previous_output_sha256", ""),
                "feature_classification": classification, "feature_lock": "tools/hok_feature_update_lock.json",
            })
            row["reason"] += "; 2026-10-31 HOK feature integration selectively merged over the preserved RT56 geography, access rules and earlier English translation"
    if len(rows) != 1452 + feature_additions:
        raise RuntimeError("feature integration ledger inventory mismatch")

    #20261101_kpopmodder: Retain all prior ownership and feature provenance while updating the single compacted focus output.
    verify_democratic_layout_snapshot()
    layout = democratic_layout_lock()
    if set(layout["runtime_text"]) != {SECOND_WAVE_FOCUS_PATH} or len(rows) != 1505:
        raise RuntimeError("unreviewed democratic layout runtime or integration inventory")
    relative = SECOND_WAVE_FOCUS_PATH
    record = layout["runtime_text"][relative]
    current = remove_prospecting_focus(pre_state_split_bytes(relative, (REPO_ROOT / relative).read_bytes()))
    current_hash = hashlib.sha256(current).hexdigest().upper()
    previous = remove_democratic_layout_update(relative, current)
    previous_hash = hashlib.sha256(previous).hexdigest().upper()
    matching = [entry for entry in rows if entry["source_path"] == relative]
    if (current_hash != record["output_sha256"].upper() or len(matching) != 1
            or matching[0]["output_path"] != relative
            or matching[0]["output_sha256"] != previous_hash
            or previous_hash != record["previous_output_sha256"].upper()
            or matching[0]["feature_lock"] != "tools/hok_feature_update_lock.json"):
        raise RuntimeError("democratic placement overlay lost its exact feature ancestor or earlier provenance")
    row = matching[0]
    row.update({
        "output_sha256": current_hash,
        "democratic_layout_source_kind": layout["source_kind"],
        "democratic_layout_source_base_commit": layout["base_commit"],
        "democratic_layout_source_sha256": record["sha256"],
        "democratic_layout_source_snapshot_path": record["snapshot_path"],
        "democratic_layout_previous_output_sha256": previous_hash,
        "democratic_layout_classification": "THREE_WAY_MERGE",
        "democratic_layout_lock": "tools/hok_democratic_layout_lock.json",
    })
    row["reason"] += "; 2026-11-01 democratic layout: 32 direct placement blocks compact the 95-focus sector, preserving gameplay, all anchors, offsets and preceding source layers"

    counts.update(update_prospecting_rows(rows))
    counts.update(update_state_split_rows(rows))

    stream = io.StringIO(newline="")
    writer = csv.DictWriter(
        stream,
        fieldnames=(
            "source_path",
            "integration_class",
            "status",
            "exact_path_rt56_collision",
            "output_path",
            "reason",
            "donor_sha256",
            "output_sha256",
            "donor_source_commit",
            "donor_source_blob",
            "donor_source_sha256",
            "donor_source_checkout",
            "artwork_source_kind",
            "artwork_source_base_commit",
            "artwork_source_sha256",
            "rt56_base_sha256",
            "previous_source_commit",
            "previous_source_sha256",
            "english_translation_source_commit",
            "english_translation_source_relative",
            "english_translation_source_blob",
            "english_translation_source_sha256",
            "english_translation_source_snapshot_path",
            "english_translation_previous_output_sha256",
            "english_translation_previous_snapshot_path",
            "english_translation_classification",
            "english_translation_lock",
            "shipbuilding_source_kind",
            "shipbuilding_source_base_commit",
            "shipbuilding_source_sha256",
            "shipbuilding_source_snapshot_path",
            "shipbuilding_previous_output_sha256",
            "shipbuilding_classification",
            "shipbuilding_english_reason",
            "shipbuilding_lock",
            "feature_source_commit",
            "feature_source_blob",
            "feature_source_sha256",
            "feature_source_snapshot_path",
            "feature_previous_output_sha256",
            "feature_classification",
            "feature_lock",
            "democratic_layout_source_kind",
            "democratic_layout_source_base_commit",
            "democratic_layout_source_sha256",
            "democratic_layout_source_snapshot_path",
            "democratic_layout_previous_output_sha256",
            "democratic_layout_classification",
            "democratic_layout_lock",
        ),
        lineterminator="\n",
    )
    writer.writeheader()
    writer.writerows(rows)
    #20261108_kpopmodder: Keep the November final ledger on the default rebuild path as well as scoped updates.
    # The content layer rejects a non-identical historical ledger predecessor.
    from upstream_content_update import ledger_bytes as content_ledger_bytes
    from rt56_host_update import ledger_bytes as host_ledger_bytes
    #20261109_kpopmodder: Retain inherited provenance and append only the four registered review output revisions.
    from review_followup import ledger_bytes as review_ledger_bytes
    #20261109_kpopmodder: Append the narrow English terminology revision after every unchanged provenance layer.
    from english_terminology import ledger_bytes as terminology_ledger_bytes
    #20261110_kpopmodder: Append the reviewed industry provenance after the unchanged historical ledger layers.
    from upstream_industry_update import ledger_bytes as industry_ledger_bytes
    #20261110_kpopmodder: Apply the exact descriptor projection and two locked equipment-localisation rows after historical provenance.
    from korean_equipment_localisation import ledger_bytes as equipment_ledger_bytes
    #20261111_kpopmodder: Keep the two-line nuclear reward provenance after every immutable ledger predecessor.
    from upstream_industry_update import fission_ledger_bytes
    final = fission_ledger_bytes(equipment_ledger_bytes(industry_ledger_bytes(terminology_ledger_bytes(review_ledger_bytes(host_ledger_bytes(content_ledger_bytes(stream.getvalue().encode("utf-8"))))))))
    #20261111_kpopmodder: Append the reviewed bilateral-defense provenance after every unchanged historical ledger.
    from upstream_us_defense import ledger_bytes as defense_ledger_bytes
    final = defense_ledger_bytes(final)
    #20261112_kpopmodder: Append the reviewed city-news provenance after the unchanged historical ledger.
    from upstream_capture_news import ledger_bytes as capture_ledger_bytes
    final = capture_ledger_bytes(final)
    #20261112_kpopmodder: Index the selected scientist assets and one-name exclusion after immutable prior provenance.
    from upstream_scientists import ledger_bytes as scientist_ledger_bytes
    final = scientist_ledger_bytes(final)
    #20261114_kpopmodder: Append five exact commander revisions without changing earlier provenance or multi-output siblings.
    from upstream_commanders import ledger_bytes as commander_ledger_bytes
    final = commander_ledger_bytes(final)
    #20261120_kpopmodder: Append the exact democratic successor and its selected source provenance after older layers.
    from upstream_democratic_support import ledger_bytes as democratic_ledger_bytes
    final = democratic_ledger_bytes(final)
    final_rows = list(csv.DictReader(io.StringIO(final.decode("utf-8"), newline="")))
    final_counts = Counter(row["integration_class"] for row in final_rows)
    final_collisions = sum(row["exact_path_rt56_collision"] == "yes" for row in final_rows)
    return final, final_counts, final_collisions


#20261106_kpopmodder: Refresh the documentation fingerprint without rewriting unrelated runtime-byte audit rows.
