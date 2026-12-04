#20261203_kpopmodder: Preserve english_terminology terminology outputs in the legacy public namespace.
@lru_cache(maxsize=1)
def build_outputs() -> dict[str, bytes]:
    verify_inputs()
    outputs = {}
    for name, record in lock()['outputs'].items():
        before = previous_bytes(name)
        if not before.startswith(b'\xef\xbb\xbfl_english:'):
            raise ValueError(f'English terminology locale header/BOM drift: {name}')
        text = before.decode('utf-8-sig')
        rows = list(ROW.finditer(text))
        keys = [row[2] for row in rows]
        if len(keys) != len(set(keys)):
            raise ValueError(f'English terminology duplicate key: {name}')
        affected = {row[2] for row in rows if re.search(r'\bchaebol\b', row[4], re.I)}
        if affected != record['edits'].keys():
            raise ValueError(f'English terminology changed-key allowlist drift: {name}')
        seen = set()

        def translate(row: re.Match) -> str:
            edit = record['edits'].get(row[2])
            if edit is None:
                return row[0]
            seen.add(row[2])
            old, new = edit['before'], edit['after']
            if row[4] != old or old == new or re.search(r'\bchaebol\b|[\uac00-\ud7a3]', new, re.I):
                raise ValueError(f'English terminology source/translated meaning drift: {name}/{row[2]}')
            if (Counter(TOKENS.findall(old)) != Counter(TOKENS.findall(new))
                    or re.findall(r'\d+(?:\.\d+)?', old) != re.findall(r'\d+(?:\.\d+)?', new)):
                raise ValueError(f'English terminology changed tokens or numbers: {name}/{row[2]}')
            return row[1] + new + row[5]

        data = ROW.sub(translate, text).encode('utf-8-sig')
        if seen != record['edits'].keys() or sha(data) != record['sha256'] or len(data) != record['size']:
            raise ValueError(f'English terminology generated output drift: {name}')
        outputs[name] = data
    return outputs


