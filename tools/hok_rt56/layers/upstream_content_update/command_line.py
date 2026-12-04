#20261203_kpopmodder: Preserve upstream_content_update command line in the legacy public namespace.
def main() -> int:
    parser=argparse.ArgumentParser(description=__doc__)
    group=parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--apply',action='store_true')
    group.add_argument('--check',action='store_true')
    args=parser.parse_args()
    try:
        outputs=build_outputs()
        #20261109_kpopmodder: Preserve the explicit terminal review repair when this older writer is invoked directly.
        from review_followup import finalize_outputs as review_finalize_outputs
        outputs=review_finalize_outputs(outputs)
        preflight_outputs(outputs)
        pending=[]
        for relative,data in outputs.items():
            path=ROOT/relative
            current=path.read_bytes() if path.is_file() else None
            if current==data:
                continue
            if not args.apply:
                raise ValueError(f'November runtime mismatch: {relative}')
            #20261108_kpopmodder: Retain fail-closed protection while accepting a specifically recorded prior generated revision.
            record=lock()['outputs'][relative]
            accepted={record.get('previous_sha256'),*record.get('accepted_previous_outputs',[])}
            #20261114_kpopmodder: Admit only the verified immediate commander predecessor after the common preflight.
            from upstream_commanders import lock as commander_lock
            commander_record=commander_lock()['outputs'].get(relative)
            if commander_record:
                accepted.add(commander_record['previous_sha256'])
            if (sha(current) if current is not None else None) not in accepted:
                raise ValueError(f'refusing independently changed runtime: {relative}')
            pending.append((path,data))
        verify_inputs()
        for path,data in pending:
            path.parent.mkdir(parents=True,exist_ok=True)
            path.write_bytes(data)
        print(f'PASS November HOK content: {len(outputs)} independently pinned outputs; prior 15-state map and source pins retained')
        return 0
    except (ValueError,KeyError,FileNotFoundError) as exc:
        print(f'ERROR: {exc}',file=sys.stderr)
        return 1

