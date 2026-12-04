#20261203_kpopmodder: Preserve upstream_scientists name exclusions in the legacy public namespace.
@lru_cache(maxsize=1)
def name_exclusions_manifest() -> dict:
    config = lock()["name_exclusions"]
    result = json.loads(frozen("source-manifest.json", config["source_manifest_sha256"], root=NAME_SNAPSHOT))
    documents = {"docs/data/HOK_KOREAN_RANDOM_NAME_LOCALISATION_MANIFEST.json",
                 "docs/incidents/2026-11-12-korean-random-name-localisation.md"}
    if (result.get("schema_version") != 1 or result.get("source_commit") != lock()["source_commit"]
            or set(result.get("sources", {})) != {NAMES_SOURCE}
            or set(result.get("documents", {})) != documents
            or result.get("predecessor", {}).get("source_manifest_sha256") != lock()["source_manifest_sha256"]
            or result["predecessor"].get("donor_name_sha256") != manifest()["sources"][NAMES_SOURCE]["sha256"]
            or result.get("selected_output", {}).get("path") != NAMES
            or result["selected_output"].get("sha256") != config["intermediate_output_sha256"]
            or result["selected_output"].get("size") != config["intermediate_output_size"]):
        raise ValueError("additional Korean name snapshot inventory or predecessor drift")
    for group, prefix in (("sources", "source/"), ("documents", "documents/")):
        for name, record in result[group].items():
            if record["snapshot"] != prefix + name:
                raise ValueError(f"additional Korean name snapshot path drift: {name}")
            frozen(record["snapshot"], record["sha256"], record["size"], root=NAME_SNAPSHOT)
    contract = result.get("final_name_contract", {})
    if ({field: contract.get(field) for field in ("male", "female", "surnames")} != config["final_counts"]
            or any(contract.get("additional_" + gender + "_removed") != list(values)
                   for gender, values in EXCLUDED_NAMES.items())):
        raise ValueError("additional Korean name source exclusion inventory drift")
    return result


def apply_name_exclusions() -> bytes:
    from build_shared_overrides import one_block
    earlier = manifest()["sources"][NAMES_SOURCE]
    later = name_exclusions_manifest()["sources"][NAMES_SOURCE]
    before = frozen(earlier["snapshot"], earlier["sha256"], earlier["size"]).decode("utf-8-sig")
    after = frozen(later["snapshot"], later["sha256"], later["size"], root=NAME_SNAPSHOT).decode("utf-8-sig")
    old_kor, new_kor = one_block(before, "KOR"), one_block(after, "KOR")
    source_newline = "\r\n" if "\r\n" in before else "\n"
    if (before.count(old_kor) != 1 or FOLLOWUP_NOTE in before
            or before.replace(old_kor, FOLLOWUP_NOTE + source_newline + new_kor, 1) != after):
        raise ValueError("additional donor name changes extend beyond KOR and its single contributor note")
    proof = old_kor
    for gender, excluded in EXCLUDED_NAMES.items():
        old_names = one_block(one_block(old_kor, gender, top_level=False), "names", top_level=False)
        new_names = one_block(one_block(new_kor, gender, top_level=False), "names", top_level=False)
        token_lists = []
        for block in (old_names, new_names):
            body = re.sub(r"#[^\r\n]*", "", block[block.index("{") + 1:-1])
            token_lists.append(re.findall(r'"[^"\r\n]*"|[^\s{}=]+', body))
        old_tokens, new_tokens = token_lists
        if (any(sum(token.strip('"') == value for token in old_tokens) != 1 for value in excluded)
                or [token for token in old_tokens if token.strip('"') not in excluded] != new_tokens
                or len(new_tokens) != lock()["name_exclusions"]["final_counts"][gender]):
            raise ValueError(f"additional Korean name deletion changes quoting, order or unselected names: {gender}")
        if proof.count(old_names) != 1:
            raise ValueError(f"ambiguous Korean name source block: {gender}")
        proof = proof.replace(old_names, new_names, 1)
    if proof != new_kor:
        raise ValueError("additional Korean name deletion changes surnames, callsigns or unrelated KOR statements")
    initial = initial_names()
    newline = "\r\n" if b"\r\n" in initial else "\n"
    old_output = old_kor.replace("\r\n", "\n").replace("\n", newline).encode()
    new_output = (FOLLOWUP_NOTE + newline + new_kor.replace("\r\n", "\n").replace("\n", newline)).encode()
    if initial.count(old_output) != 1:
        raise ValueError("additional Korean name exclusion lost its exact compatibility ancestor")
    return initial.replace(old_output, new_output, 1)


#20261112_kpopmodder: Extend the same Korean portrait owner while retaining every historical scientist and name pin.
