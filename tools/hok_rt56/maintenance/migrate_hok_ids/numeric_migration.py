#20261203_kpopmodder: Preserve migrate_hok_ids numeric migration in the legacy public namespace.
def replace_tokens(data: bytes, mapping: dict[int, int]) -> bytes:
    result = data
    for old, new in sorted(mapping.items(), reverse=True):
        result = re.sub(
            rb"(?<![0-9])" + str(old).encode() + rb"(?![0-9])",
            str(new).encode(),
            result,
        )
    return result


