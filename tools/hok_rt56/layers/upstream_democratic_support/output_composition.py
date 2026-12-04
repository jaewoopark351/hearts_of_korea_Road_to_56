#20261203_kpopmodder: Preserve upstream_democratic_support output composition in the legacy public namespace.
def preview_outputs() -> dict[str, bytes]:
    result = {}
    for name in sorted(PATHS):
        if name.startswith('localisation/'):
            data = locale_output(name)
        elif name == FOCUS:
            data = focus_output()
        elif name == AI:
            data = previous_bytes(name)
            newline = b'\r\n' if b'\r\n' in data else b'\n'
            anchor = b'\t\tKOR_begin_rearmament' + newline
            data = replace_once(data, anchor, anchor + b'\t\t' + NOTE.encode() + newline + b'\t\t' + NEW_FOCUS.encode() + newline, 'historical AI')
        elif name == HISTORY:
            data = previous_bytes(name)
            newline = b'\r\n' if b'\r\n' in data else b'\n'
            data = replace_once(data, b'capital = 1114 # Nanjing' + newline,
                b'capital = 1114 # Nanjing' + newline + NOTE.encode() + newline + b'recruit_character = HOK_KCH_weng_wenhao' + newline, 'KCH startup')
        elif name == DECISIONS:
            data = previous_bytes(name)
            newline = b'\r\n' if b'\r\n' in data else b'\n'
            normalized = data.replace(b'\r\n', b'\n')
            start, end = span(normalized, 'KOR_New_China_Government')
            block = normalized[start:end]
            # The reviewed recognition block changes only its repeated mainland-core list.
            if b'annex_country = { target = CHI }' not in block or b'set_cosmetic_tag = KCH_china' not in block:
                raise ValueError('democratic recognition contract drift')
            anchor = block.index(b'set_cosmetic_tag = KCH_china') + len(b'set_cosmetic_tag = KCH_china')
            inner_start, inner_end = span(block[anchor:], 'hidden_effect')
            inner_start, inner_end = inner_start + anchor, inner_end + anchor
            replacement = b'\t\t\t\t' + NOTE.encode() + b'\n\t\t\t\thidden_effect = { HOK_KOR_chinese_government_grant_mainland_cores = yes }'
            block = block[:inner_start] + replacement + block[inner_end:]
            data = (normalized[:start] + block + normalized[end:]).replace(b'\n', newline)
        else:
            data = source(name)
            if name.endswith('HOK_KOR_chinese_government_state_triggers.txt'):
                newline = b'\r\n' if b'\r\n' in data else b'\n'
                normalized = data.replace(b'\r\n', b'\n')
                start, end = span(normalized, 'HOK_KOR_chinese_government_is_mainland')
                block = b'HOK_KOR_chinese_government_is_mainland = {\n\tOR = {\n' + b''.join(f'\t\tstate = {state}\n'.encode() for state in region_ids()) + b'\t}\n}'
                data = (normalized[:start] + NOTE.encode() + b'\n' + block + normalized[end:]).replace(b'\n', newline)
            elif name.endswith('HOK_KOR_chinese_government_effects.txt'):
                data = replace_once(data, b'HOK_KOR_chinese_government_passes = 63',
                    f'HOK_KOR_chinese_government_passes = {len(region_ids())}'.encode(), 'bounded geographic expansion')
            elif name == JAPANESE_EFFECTS:
                newline = b'\r\n' if b'\r\n' in data else b'\n'
                before = b'\t\tKOR = {\n\t\t\tadd_to_faction = PREV\n'
                after = (b'\t\tKOR = {\n'
                    b"\t\t\t#20261120_kpopmodder: Invite the Japanese democratic rebel through Korea's existing faction leader when Korea is a member.\n"
                    b'\t\t\tif = {\n'
                    b'\t\t\t\tlimit = { is_in_faction = yes is_faction_leader = no }\n'
                    b'\t\t\t\tfaction_leader = { add_to_faction = PREV.PREV }\n'
                    b'\t\t\t} else = {\n'
                    b'\t\t\t\tadd_to_faction = PREV\n'
                    b'\t\t\t}\n')
                data = replace_once(data.replace(b'\r\n', b'\n'), before, after,
                    'Japanese nonleader faction invitation').replace(b'\n', newline)
        result[name] = data
    return result


@lru_cache(maxsize=1)
def build_outputs() -> dict[str, bytes]:
    outputs = preview_outputs()
    for name, data in outputs.items():
        record = lock()['outputs'][name]
        if sha(data) != record['sha256'] or len(data) != record['size']:
            raise ValueError(f'democratic generated output drift: {name}')
    #20261205_kpopmodder: Keep the verified November generation as the ancestor of the bounded December focus reward.
    from upstream_december_update import finalize_one as december_finalize
    return {name: december_finalize(name, data) for name, data in outputs.items()}


