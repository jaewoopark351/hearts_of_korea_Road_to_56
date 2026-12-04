#20261203_kpopmodder: Preserve check_korean_second_wave civic sources in the legacy public namespace.
def historical_civic_payload(relative: str, data: bytes) -> bytes:
    #20261107_kpopmodder: Reject split drift before invoking strict older layer reversals.
    from korean_state_split import historical_bytes
    data = historical_bytes(relative, data)
    #20261020_kpopmodder: The new naval policy must project to the exact previously audited source first.
    data = remove_shipbuilding_update(relative, data)
    #20261020_kpopmodder: Undo only the exact approved translation before checking older preservation contracts.
    data = remove_english_translation(relative, data)
    record = civic_update_lock()["runtime_text"].get(relative, {})
    return remove_civic_update(relative, data) if "previous_output_sha256" in record else data


def civic_documents() -> tuple[dict[str, bytes], dict[str, Block]]:
    #20261107_kpopmodder: Keep the civic comparison on its exact pre-split output.
    payloads = {relative: read_check_payload(ROOT / relative) for relative in CIVIC_UPDATE_RUNTIME_PATHS}
    return payloads, {relative: parse(remove_shipbuilding_update(relative, data).decode("utf-8-sig")) for relative, data in payloads.items()
                      if Path(relative).suffix in (".txt", ".gfx", ".gui")}


def civic_expected_payload(relative: str, data: bytes) -> bytes:
    """Reconstruct reviewed hunks independently of the production apply helper."""
    record = civic_update_lock()["runtime_text"].get(relative, civic_update_lock()["runtime_assets"].get(relative))
    if "previous_output_sha256" in record:
        ancestor = remove_civic_update(relative, data)
        if relative == FOCUS_PATH:
            require(parse(ancestor.decode("utf-8-sig")) == expected_script(relative),
                    "civic overlay changed the historical ordered focus ancestor")
        result = ancestor
        newline = b"\r\n" if b"\r\n" in ancestor else b"\n"
        for edit in record["edits"]:
            before = ("\n".join(edit["before_lines"]) + "\n").encode().replace(b"\n", newline)
            after = ("\n".join(edit["after_lines"]) + "\n").encode().replace(b"\n", newline)
            require(before and result.count(before) == 1, f"civic hunk anchor missing or duplicated: {relative}")
            result = result.replace(before, after, 1)
        return result
    result = read_civic_source(relative)
    for edit in record.get("transformations", ()):
        before, after = edit["before"].encode(), edit["after"].encode()
        require(result.count(before) == edit["count"], f"civic transformation source count changed: {relative}")
        result = result.replace(before, after)
    return result


def check_civic_source(payloads: dict[str, bytes], documents: dict[str, Block]) -> None:
    lock = civic_update_lock()
    records = {**lock["runtime_text"], **lock["runtime_assets"]}
    require(len(lock["runtime_text"]) == 23 and len(lock["runtime_assets"]) == 8
            and len(records) == 31 and set(payloads) == set(records), "civic 23-text/8-asset source allowlist changed")
    require({path for path, row in lock["runtime_text"].items() if "previous_output_sha256" in row}
            == {FOCUS_PATH, "common/decisions/KOR_decision.txt"}, "civic existing-file delta changed")
    expected_docs = {}
    for relative, data in payloads.items():
        data = remove_shipbuilding_update(relative, data)
        data = remove_english_translation(relative, data)
        require(hashlib.sha256(data).hexdigest().upper() == records[relative]["output_sha256"],
                f"civic pinned output differs: {relative}")
        expected = civic_expected_payload(relative, data)
        require(data == expected, f"civic complete immutable source delta differs: {relative}")
        if Path(relative).suffix in (".txt", ".gfx", ".gui"):
            expected_docs[relative] = parse(expected.decode("utf-8-sig"))
    # Every historical generated output and the three separately shipped sources stay byte-exact.
    for relative, digest in {**lock["preserved_outputs"], **lock["preserved_runtime"]}.items():
        #20261107_kpopmodder: Preserve civic non-selection hashes underneath the exact split projection.
        data = remove_english_translation(relative, remove_shipbuilding_update(relative, read_check_payload(ROOT / relative)))
        require(hashlib.sha256(data).hexdigest().upper() == digest,
                f"civic update changed an unselected output: {relative}")
    require(documents.keys() == expected_docs.keys(), "civic ordered script inventory changed")
    for relative, expected in expected_docs.items():
        require(documents[relative] == expected, f"civic entire ordered AST differs: {relative}")


