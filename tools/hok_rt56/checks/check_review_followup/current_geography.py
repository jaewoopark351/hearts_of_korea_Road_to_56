#20261203_kpopmodder: Preserve check_review_followup current geography in the legacy public namespace.
def _check_current_geography() -> None:
    state = (ROOT / "history/states/1153-Hwanghaebuk.txt").read_bytes()
    tokens = _tokens(state)
    province_blocks = []
    for index, (token, _start, _end) in enumerate(tokens):
        if token == "provinces" and index + 2 < len(tokens):
            _require([item[0] for item in tokens[index + 1:index + 3]] == ["=", "{"],
                     "unexpected Hwanghaebuk province syntax")
            stop = _closing(tokens, index + 2)
            province_blocks.append([item[0] for item in tokens[index + 3:stop]])
    _require(province_blocks == [["7070", "10065", "11915", "13560"]],
             "reviewed Hwanghaebuk province membership changed")
    _require(sum([item[0] for item in tokens[index:index + 3]] == ["id", "=", "1153"]
                 for index in range(max(0, len(tokens) - 2))) == 1,
             "reviewed Hwanghaebuk state ID changed")
    required = {"7070", "10065", "11915", "13560"}
    rows: dict[str, list[bytes]] = {}
    for row in (ROOT / "map/definition.csv").read_bytes().splitlines():
        fields = row.split(b";")
        identifier = fields[0].decode("ascii")
        if identifier in required:
            _require(identifier not in rows, f"duplicate reviewed province definition: {identifier}")
            rows[identifier] = fields
    _require(set(rows) == required and all(len(fields) >= 6 and fields[4:6] == [b"land", b"false"]
                                         for fields in rows.values()),
             "reviewed Hwanghaebuk provinces are not all inland land provinces")


