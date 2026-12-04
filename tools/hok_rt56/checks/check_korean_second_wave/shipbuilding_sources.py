#20261203_kpopmodder: Preserve check_korean_second_wave shipbuilding sources in the legacy public namespace.
def shipbuilding_documents() -> tuple[dict[str, bytes], dict[str, Block], dict[str, Block]]:
    lock = shipbuilding_update_lock()
    #20261107_kpopmodder: Preserve the naval module's exact prior bytes beneath the state split.
    payloads = {relative: remove_feature_update(relative, read_check_payload(ROOT / relative))
                for relative in (*lock["runtime_text"], *lock["runtime_assets"])}
    documents = {relative: parse(data.decode("utf-8-sig")) for relative, data in payloads.items()
                 if Path(relative).suffix in (".txt", ".gfx")}
    ancestors = {relative: parse(_remove_shipbuilding_update(relative, payloads[relative]).decode("utf-8-sig"))
                 for relative in SHIPBUILDING_EXISTING}
    return payloads, documents, ancestors


def check_shipbuilding_source(payloads: dict[str, bytes]) -> None:
    lock = shipbuilding_update_lock()
    text_paths = SHIPBUILDING_EXISTING | {SHIPBUILDING_NEW_IDEAS, SHIPBUILDING_GFX, *SHIPBUILDING_LOCALES}
    require(set(lock["runtime_text"]) == text_paths and set(lock["runtime_assets"]) == set(SHIPBUILDING_SPRITES.values()),
            "shipbuilding seven-text/two-asset source allowlist changed")
    records = {**lock["runtime_text"], **lock["runtime_assets"]}
    require(set(payloads) == set(records), "missing or extra shipbuilding runtime payload")
    require({relative for relative, row in lock["runtime_text"].items() if "previous_output_sha256" in row}
            == SHIPBUILDING_EXISTING, "shipbuilding must modify only three existing runtime files")
    for relative, data in payloads.items():
        require(hashlib.sha256(data).hexdigest().upper() == records[relative]["output_sha256"].upper(),
                f"shipbuilding pinned output differs: {relative}")
        if relative in SHIPBUILDING_EXISTING:
            # The inverse helper verifies the final bytes before returning a pinned ancestor.
            ancestor = _remove_shipbuilding_update(relative, data)
            require(hashlib.sha256(ancestor).hexdigest().upper()
                    == records[relative]["previous_output_sha256"].upper(),
                    f"shipbuilding changed its historical ancestor: {relative}")
        elif relative != SHIPBUILDING_LOCALES[0]:
            require(data == read_shipbuilding_source(relative), f"shipbuilding source copy differs: {relative}")
    # Retain the exact preceding English and civic outputs, rather than projecting away arbitrary edits.
    for relative, digest in lock.get("preserved_outputs", {}).items():
        #20261107_kpopmodder: Compare unselected naval outputs to the verified pre-split ancestor.
        require(hashlib.sha256(remove_feature_update(relative, read_check_payload(ROOT / relative))).hexdigest().upper() == digest.upper(),
                f"shipbuilding changed an unselected generated output: {relative}")


