#20261203_kpopmodder: Preserve upstream_state_references decision targets in the legacy public namespace.
def _decision_references(text: str) -> str:
    #20261108_kpopmodder: Complete all matching condition/controller/civil-war/ordinary paths together.
    for identifier, (old, additions) in REGIONS.items():
        text = _edit_block(text, identifier, lambda block, old=old, additions=additions:
            _expand_lists(block, ("controls_state", "set_state_controller", "transfer_state"), old, additions, 4))
    def japan(block: str) -> str:
        old = (282, 528, 529, 530, 531, 532, 533, 534, 535, 536)
        block = _expand_lists(block, ("controls_state", "transfer_state"), old, JAPAN_ADDITIONS, 3)
        return _expand_cores(block, "KJP", 536, JAPAN_ADDITIONS)
    text = _edit_block(text, "KOR_establish_protectorate_states_of_japan", japan)
    text = _edit_block(text, "KOR_New_China_Government", lambda b: _expand_cores(b, "KCH", 756, CHINA_CORE_ADDITIONS))
    def tsushima(block: str) -> str:
        block = _replace_once(block, "set_state_name = STATE_KR_992", "set_state_name = STATE_KR_1027", "Tsushima name")
        return _replace_once(block, "transfer_state = 992", "transfer_state = 1147", "Tsushima transfer")
    return _edit_block(text, "KOR_admission_tsushima_to_the_federation", tsushima)


