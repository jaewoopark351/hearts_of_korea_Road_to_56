#20261203_kpopmodder: Preserve check_korean_second_wave civic check composition in the legacy public namespace.
def check_civic_update(payloads: dict[str, bytes] | None = None, documents: dict[str, Block] | None = None) -> None:
    if payloads is None or documents is None:
        payloads, documents = civic_documents()
    check_civic_source(payloads, documents)
    check_civic_semantics(documents)
    check_civic_presentation(payloads, documents)


def run_civic_checks() -> None:
    check_civic_update()
    print("PASS civic source/contracts: 31 selected outputs, 472 playable focuses plus legacy lookup, 13 decisions, 20 ideas, 11 events; seeds/clamps/tier replacement, PP/cooldown, country callbacks, inlay/localisation/artwork closure; 405 earlier generated outputs unchanged")
    print("STATIC ONLY: no engine evaluation, UI, progression, save, AI, DLC or multiplayer proof.")


