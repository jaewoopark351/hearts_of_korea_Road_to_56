#20261203_kpopmodder: Preserve check_korean_second_wave shipbuilding check composition in the legacy public namespace.
def run_shipbuilding_checks() -> None:
    payloads, documents, ancestors = shipbuilding_documents()
    check_shipbuilding_source(payloads)
    check_shipbuilding_semantics(documents, ancestors)
    check_shipbuilding_presentation(payloads, documents)
    check_shipbuilding_references()
    print("PASS emergency shipbuilding: exact three-file delta, nine runtime outputs; PP150/180-day repeatable no-stack policy; eight immediate -50% costs; permanent dockyard +30%; legacy milestones/rewards preserved")
    print("PASS emergency shipbuilding presentation: four bilingual keys, translated English, two local DDS/sprites and current host equipment archetype closure")
    print("SCOPED STATIC ONLY: historical descriptor assertions remain enforced; no RT56 engine, UI, natural expiry, progression, AI, DLC, save or multiplayer proof.")


