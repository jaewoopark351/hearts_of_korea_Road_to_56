#20261203_kpopmodder: Preserve prune_non_korean_content localisation pruning in the legacy public namespace.
def remove_localisation_keys(raw: bytes, keys: set[str]) -> bytes:
    bom = raw.startswith(b"\xef\xbb\xbf")
    text = (raw[3:] if bom else raw).decode("utf-8")
    kept: list[str] = []
    removed: set[str] = set()
    pattern = re.compile(r"^[ \t]*([^#\s][^:]*):[0-9]+[ \t]+")
    for line in text.splitlines(keepends=True):
        match = pattern.match(line)
        if match and match.group(1) in keys:
            removed.add(match.group(1))
        else:
            kept.append(line)
    missing = keys - removed
    if missing:
        raise PruneError(f"missing localisation keys scheduled for removal: {sorted(missing)}")
    result = "".join(kept)
    if any(re.search(rf"(?m)^[ \t]*{re.escape(key)}:", result) for key in keys):
        raise PruneError("removed localisation key remains")
    return (b"\xef\xbb\xbf" if bom else b"") + result.encode("utf-8")


def build_setup_localisation(relative: str) -> bytes:
    raw = (HOK_ROOT / relative).read_bytes()
    result = remove_localisation_keys(raw, REMOVE_SETUP_LOCALISATION)
    old = (
        "게임 시작 전 난이도를 정예병으로 하고, 한국을 제외한 모든 국가들을 강화하고, "
        "중뽕옵션, 핀뽕옵션, 동시베리아 보급여건 강화 옵션 사용 시, 훨신 더 어려운"
    ).encode("utf-8")
    new = (
        "게임 시작 전 난이도를 정예병으로 하고 한국을 제외한 모든 국가를 강화하면, "
        "훨씬 더 어려운"
    ).encode("utf-8")
    if result.count(old) != 1:
        raise PruneError(f"expected one obsolete Ragnarok description in {relative}")
    result = result.replace(old, new)
    text = result.decode("utf-8-sig")
    newline = "\r\n" if "\r\n" in text else "\n"
    marker = ' hokRagnarok.6.a:0 "작은 고추(Little Red Pepper)의 매운 맛을 보여주마."'
    if text.count(marker) != 1 or "hokRagnarok.7.t:" in text:
        raise PruneError(f"unexpected Ragnarok localisation baseline in {relative}")
    addition = newline.join(
        (
            "",
            ' hokRagnarok.7.t:0 "전 세계의 결집"',
            ' hokRagnarok.7.d:0 "영국을 중심으로 세계 각국이 대한민국을 무너뜨리기 위한 하나의 전선으로 결집했습니다. 이제 물러설 곳은 없습니다."',
            ' hokRagnarok.7.a:0 "모두 덤벼라."',
        )
    )
    text = text.replace(marker, marker + newline + addition)
    return b"\xef\xbb\xbf" + text.encode("utf-8")


def build_event_localisation(relative: str) -> bytes:
    return remove_localisation_keys(
        (HOK_ROOT / relative).read_bytes(), REMOVE_EVENT_LOCALISATION
    )


