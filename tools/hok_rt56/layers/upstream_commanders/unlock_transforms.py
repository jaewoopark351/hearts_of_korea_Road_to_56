#20261203_kpopmodder: Preserve upstream_commanders unlock transforms in the legacy public namespace.
def focus_delta(data: bytes) -> bytes:
    newline = b'\r\n' if b'\r\n' in data else b'\n'
    # The historical focus preserves spaces before this line; anchor its content rather than indentation.
    hits = list(re.finditer(rb'(?m)^([\t ]*)show_ideas_tooltip = beomdo_hong\r?$', data))
    if len(hits) != 1: raise ValueError('commander target focus tooltip anchor drift')
    hit = hits[0]
    insertion = newline.join((b'', b'\t\t\t#20261114_kpopmodder: Show the three military roles unlocked by this focus.',
                             *(b'\t\t\tshow_unit_leaders_tooltip = ' + name.encode() for name in IDS)))
    # Match.end includes the CR in CRLF; append after the complete existing line ending.
    end = hit.end() - (1 if data[hit.end()-1:hit.end()] == b'\r' else 0)
    return data[:end] + insertion + data[end:]


def history_delta(data: bytes) -> bytes:
    newline = b'\r\n' if b'\r\n' in data else b'\n'
    anchor = b'##Korean start setup###'
    insertion = newline.join((b'#20261114_kpopmodder: Mark new games for focus-based commander unlocks while preserving legacy saves.',
                              b'set_country_flag = ' + MARKER.encode(), b'', anchor))
    return replace_once(data, anchor, insertion, 'new-game history marker')


def locale_delta(data: bytes, *, english: bool = False) -> bytes:
    newline = b'\r\n' if b'\r\n' in data else b'\n'
    header = b'l_english:' if english else b'l_korean:'
    data = replace_once(data, header + newline, header + newline + NOTE + newline, 'paired locale contributor note')
    pattern = rb'(?m)^( GOOKPPONG_ENABLED_TEXT_DESC:0 ")([^\r\n]*)("\r?$)'
    rows = list(re.finditer(pattern, data))
    if len(rows) != 1: raise ValueError('commander setup description key drift')
    row = rows[0]
    removed = (b' It also gains the capable generals Hong Beom-do, Kim Jwa-jin and Ahn Jung-geun, who are unavailable in the normal Korean start.'
               if english else ', 그리고 기존 한국에는 없는 좋은 성능의 장군 홍범도, 김좌진, 안중근을 추가로 가지고 시작합니다.'.encode())
    replacement = b'' if english else '을 가지고 시작합니다.'.encode()
    value = replace_once(row[2], removed, replacement, 'commander-only option promise')
    return data[:row.start(2)] + value + data[row.end(2):]


