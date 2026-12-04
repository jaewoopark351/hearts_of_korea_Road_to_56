#20261203_kpopmodder: Preserve migrate_hok_ids localisation repairs in the legacy public namespace.
def add_phi_free_localisation(relative: str, data: bytes) -> bytes:
    """Complete the reachable Philippine liberation cosmetic tag."""
    phi_keys = (
        b"PHI_free_democratic:",
        b"PHI_free_democratic_DEF:",
        b"PHI_free_democratic_ADJ:",
    )
    present = tuple(key in data for key in phi_keys)
    if all(present):
        return data
    if any(present):
        raise ValueError(f"partial pre-existing PHI_free localisation in {relative}")
    marker = b' NZL_aotearoa_democratic:0 "'
    marker_start = data.find(marker)
    if marker_start < 0:
        raise ValueError(f"missing Asia-liberation localisation marker in {relative}")
    line_feed = data.find(b"\n", marker_start)
    if line_feed < 0:
        raise ValueError(f"unterminated localisation marker in {relative}")
    line_end = line_feed + 1
    newline = b"\r\n" if data[line_feed - 1:line_end] == b"\r\n" else b"\n"
    if relative.endswith("_english.yml"):
        lines = (
            ' PHI_free_democratic:0 "Free Republic of the Philippines"',
            ' PHI_free_democratic_DEF:0 "the Free Republic of the Philippines"',
            ' PHI_free_democratic_ADJ:0 "Philippine"',
        )
    else:
        lines = (
            ' PHI_free_democratic:0 "필리핀 자유 공화국"',
            ' PHI_free_democratic_DEF:0 "필리핀 자유 공화국"',
            ' PHI_free_democratic_ADJ:0 "필리핀"',
        )
    addition = newline.join(line.encode("utf-8") for line in lines) + newline
    return data[:line_end] + addition + data[line_end:]


def repair_country_localisation(relative: str, data: bytes) -> bytes:
    data = add_phi_free_localisation(relative, data)
    mon_keys = {
        b"MON_fascism",
        b"MON_fascism_DEF",
        b"MON_democratic",
        b"MON_democratic_DEF",
        b"MON_neutrality",
        b"MON_neutrality_DEF",
        b"MON_communism",
        b"MON_communism_DEF",
    }
    pattern = re.compile(rb"^[ \t]*([A-Za-z0-9_]+):[0-9]+")
    removed: set[bytes] = set()
    kept: list[bytes] = []
    for line in data.splitlines(keepends=True):
        match = pattern.match(line)
        if match and match.group(1) in mon_keys:
            removed.add(match.group(1))
            continue
        if line.strip() == b"#MON countrie name":
            continue
        kept.append(line)
    if removed and removed != mon_keys:
        missing = sorted(key.decode() for key in mon_keys - removed)
        raise ValueError(f"partial MON localisation block in {relative}: missing {missing}")
    result = b"".join(kept)
    if any(key + b":" in result for key in mon_keys):
        raise ValueError(f"MON localisation override remains in {relative}")
    jap_keys = {
        b"JAP_yamato_kyowakoku",
        b"JAP_yamato_kyowakoku_DEF",
        b"JAP_yamato_kyowakoku_ADJ",
        b"JAP_daiwa_mingoku",
        b"JAP_daiwa_mingoku_DEF",
        b"JAP_daiwa_mingoku_ADJ",
        b"JAP_fuso_gasshukoku",
        b"JAP_fuso_gasshukoku_DEF",
        b"JAP_fuso_gasshukoku_ADJ",
    }
    removed_jap: set[bytes] = set()
    kept = []
    for line in result.splitlines(keepends=True):
        match = pattern.match(line)
        if match and match.group(1) in jap_keys:
            removed_jap.add(match.group(1))
            continue
        if line.strip() == b"#JAP Republican Japan":
            continue
        kept.append(line)
    if removed_jap and removed_jap != jap_keys:
        missing = sorted(key.decode() for key in jap_keys - removed_jap)
        raise ValueError(f"partial orphan JAP localisation block in {relative}: missing {missing}")
    result = b"".join(kept)
    if any(key + b":" in result for key in jap_keys):
        raise ValueError(f"orphan JAP localisation remains in {relative}")
    raj_key = b"RAJ_bharat_democratic"
    removed_raj = False
    kept = []
    for line in result.splitlines(keepends=True):
        match = pattern.match(line)
        if match and match.group(1) == raj_key:
            if removed_raj:
                raise ValueError(f"duplicate orphan RAJ localisation in {relative}")
            removed_raj = True
            continue
        kept.append(line)
    result = b"".join(kept)
    if raj_key + b":" in result:
        raise ValueError(f"orphan RAJ localisation remains in {relative}")
    return result


