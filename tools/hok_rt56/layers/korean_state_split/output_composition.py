#20261203_kpopmodder: Preserve korean_state_split output composition in the legacy public namespace.
@lru_cache(maxsize=1)
def build_outputs() -> dict[str,bytes]:
    verify_inputs()
    from korean_state_split_content import content_paths,apply_content,additions,port_localisation_outputs
    from korean_state_split_shared import apply_shared,current_shared_inputs
    outputs=state_outputs()
    outputs['map/buildings.txt']=building_output(outputs)
    for relative in content_paths(): outputs[relative]=apply_content(relative,compat_before(relative))
    outputs.update(additions())
    #20261107_kpopmodder: Explain the exact naval/nuclear successor preferences without changing the facility effects.
    outputs.update(port_localisation_outputs(compat_before))
    from rt56_host_update import legacy_shared_inputs
    legacy=legacy_shared_inputs()
    for relative,data in current_shared_inputs(frozen_inputs=legacy or None).items():
        outputs[relative]=apply_shared(relative,data,OLD_STATES|NEW_STATES)
    # Separate, bounded correction for the already localized Tsushima key.
    relative='history/states/1147-Tsushima.txt'
    previous=compat_before(relative)
    if previous.count(b'name="STATE_1088"')!=1: raise ValueError('Tsushima legacy display anchor changed')
    outputs[relative]=previous.replace(b'name="STATE_1088"',b'name="STATE_1147"',1)
    return outputs

def main() -> int:
    parser=argparse.ArgumentParser()
    group=parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--apply',action='store_true')
    group.add_argument('--check',action='store_true')
    args=parser.parse_args()
    try:
        outputs=build_outputs()
        records=lock()['outputs']
        if set(outputs)!=set(records): raise ValueError('state-split output allowlist changed')
        mismatches=[]
        pending=[]
        for name,data in outputs.items():
            record=records[name]
            if sha(data)!=record['sha256']: raise ValueError(f'unreviewed generated split output: {name}')
            #20261108_kpopmodder: Enforce actual final bytes while retaining immutable historical split hashes.
            from upstream_content_update import finalize_one as content_finalize
            data=content_finalize(name,data)
            from rt56_host_update import finalize_one as host_finalize
            data=host_finalize(name,data)
            #20261109_kpopmodder: Check/write final review bytes without changing the historical split output pin.
            from review_followup import finalize_one as review_finalize
            data=review_finalize(name,data)
            #20261205_kpopmodder: Compare the checked December startup successor while retaining the old split generation pin.
            from upstream_december_update import finalize_one as december_finalize
            data=december_finalize(name,data)
            #20261110_kpopmodder: Protect and admit only exact registered industry ancestors when this older CLI advances them.
            from upstream_industry_update import lock as industry_lock, preflight_outputs as industry_preflight
            industry_preflight({name:data})
            path=ROOT/name
            current=path.read_bytes() if path.is_file() else None
            if current==data: continue
            if args.apply:
                allowed={record['sha256'],record.get('previous_sha256'),*record.get('accepted_previous_outputs',[])}
                industry_record=industry_lock()['outputs'].get(name)
                if industry_record:
                    allowed.add(industry_record['previous_sha256'])
                #20261111_kpopmodder: Advance only the exact pre-defense payload when this older writer regenerates the reviewed module.
                from upstream_us_defense import lock as defense_lock
                defense_record=defense_lock()['outputs'].get(name)
                if defense_record and defense_record['previous_sha256']:
                    allowed.add(defense_record['previous_sha256'])
                #20261114_kpopmodder: Advance only the exact commander predecessor protected by industry preflight.
                from upstream_commanders import lock as commander_lock
                commander_record=commander_lock()['outputs'].get(name)
                if commander_record:
                    allowed.add(commander_record['previous_sha256'])
                if current is not None and sha(current) not in allowed:
                    raise ValueError(f'refusing independently modified output: {name}')
                pending.append((path,data))
            else: mismatches.append(name)
        if mismatches: raise ValueError(f'state-split runtime mismatches: {mismatches}')
        verify_inputs()
        for path,data in pending:
            path.parent.mkdir(parents=True,exist_ok=True)
            path.write_bytes(data)
        print(f'PASS Korean state split: {len(outputs)} deterministic outputs; 15 Korean states; six collision-free IDs; preserved source layers')
        return 0
    except (ValueError,KeyError,FileNotFoundError) as exc:
        print(f'ERROR: {exc}',file=sys.stderr);return 1

