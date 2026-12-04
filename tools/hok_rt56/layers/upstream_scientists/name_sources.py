#20261203_kpopmodder: Preserve upstream_scientists name sources in the legacy public namespace.
def merge_names(source: bytes) -> bytes:
    from build_shared_overrides import one_block
    previous = previous_bytes(NAMES)
    newline = b"\r\n" if b"\r\n" in previous else b"\n"
    old = b"\t\t\tAejung Chaewon Hyeja Jiyoung Seongja Yeojin Kyunghee Geunhye" + newline
    new = ("\t\t\t" + EXCLUSION_NOTE).encode() + newline + old.replace(b" Geunhye", b"")
    if previous.count(old) != 1:
        raise ValueError("scientist KOR name-exclusion ancestor drift")
    result = previous.replace(old, new, 1)
    korean = one_block(result.decode("utf-8"), "KOR")
    if korean.replace("\r\n", "\n") != one_block(source.decode("utf-8-sig"), "KOR").replace("\r\n", "\n"):
        raise ValueError("selected donor KOR names extend beyond one reviewed exclusion")
    for field, expected in (("male", 71), ("female", 16), ("surnames", 14)):
        block = one_block(korean, field, top_level=False)
        if field != "surnames":
            block = one_block(block, "names", top_level=False)
        body = re.sub(r"#[^\r\n]*", "", block[block.index("{") + 1:-1])
        values = re.findall(r'"[^"\r\n]*"|[^\s{}=]+', body)
        if len(values) != expected or "Geunhye" in values or re.search(r"[\uac00-\ud7a3]", body):
            raise ValueError(f"scientist Romanized KOR name inventory drift: {field}")
    return result


@lru_cache(maxsize=1)
def initial_names() -> bytes:
    record = manifest()["sources"][NAMES_SOURCE]
    result = merge_names(frozen(record["snapshot"], record["sha256"], record["size"]))
    transition = lock()["name_exclusions"]
    if sha(result) != transition["intermediate_output_sha256"] or len(result) != transition["intermediate_output_size"]:
        raise ValueError("initial Korean name revision changed during the selected follow-up")
    return result


#20261112_kpopmodder: Prove the later twenty-name exclusion against the immutable first capture before changing the same output.
