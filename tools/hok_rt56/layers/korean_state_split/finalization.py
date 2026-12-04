#20261203_kpopmodder: Preserve korean_state_split finalization in the legacy public namespace.
def finalize_one(relative: str | Path, data: bytes) -> bytes:
    """Let an earlier generator retain ownership without erasing this layer."""
    #20261108_kpopmodder: Preserve the new final content layer even for inherited files outside the split allowlist.
    from upstream_content_update import finalize_one as content_finalize
    from rt56_host_update import finalize_one as host_finalize, historical_generator_input
    #20261109_kpopmodder: Keep the bounded review repair last and idempotent for every existing owner.
    from review_followup import finalize_one as review_finalize, historical_bytes as review_historical
    def finish(payload: bytes) -> bytes:
        #20261205_kpopmodder: Preserve the pinned split ancestor and then apply only the checked Korean startup successor.
        from upstream_december_update import finalize_one as december_finalize
        return december_finalize(relative,review_finalize(relative,host_finalize(relative,content_finalize(relative,payload))))
    data=review_historical(relative,data)
    data=historical_generator_input(relative,data)
    name=Path(relative).as_posix()
    if not LOCK_PATH.exists(): return finish(data)
    record=lock().get('outputs',{}).get(name)
    if not record: return finish(data)
    digest=sha(data)
    if digest==record['sha256']: return finish(data)
    allowed={record.get('previous_sha256'),record.get('host_intermediate_sha256')}
    if digest not in allowed:
        raise ValueError(f'unreviewed preceding split-generator output: {name}')
    return finish(_verified_final(name))

def _verified_final(name: str) -> bytes:
    result=build_outputs()[name]
    if sha(result)!=lock()['outputs'][name]['sha256']:
        raise ValueError(f'unreviewed final split-generator output: {name}')
    return result

def finalize_outputs(outputs: dict, *, owner: str) -> dict:
    """Apply the final layer only to this generator's reviewed output family."""
    result={name:finalize_one(name,data) for name,data in outputs.items()}
    if not LOCK_PATH.exists() or not lock().get('outputs'): return result
    if owner=='focus': additions=[p for p in lock()['outputs'] if p.endswith('HOK_KOR_state_split_l_english.yml') or p.endswith('HOK_KOR_state_split_l_korean.yml')]
    elif owner=='map': additions=[p for p in lock()['outputs'] if p.startswith('history/states/') and not lock()['outputs'][p].get('previous_sha256')]
    elif owner=='east-asia': additions=['common/national_focus/japan.txt']
    else: additions=[]
    path_keys=bool(outputs) and isinstance(next(iter(outputs)),Path)
    for name in additions:
        result[Path(name) if path_keys else name]=_verified_final(name)
    #20261108_kpopmodder: Add only owner-scoped new content outputs after the prior split layer.
    from upstream_content_update import finalize_outputs as content_finalize_outputs
    #20261109_kpopmodder: Reapply the exact review layer after content-owned additions and replacements.
    from review_followup import finalize_outputs as review_finalize_outputs
    #20261111_kpopmodder: Add the new bilateral module only to its Korean focus owner after every historical overlay.
    from upstream_us_defense import finalize_outputs as defense_finalize_outputs
    return defense_finalize_outputs(review_finalize_outputs(content_finalize_outputs(result,owner=owner)),owner=owner)

