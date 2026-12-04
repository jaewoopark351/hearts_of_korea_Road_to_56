#20261203_kpopmodder: Preserve korean_state_split state history in the legacy public namespace.
def split_spec() -> dict:
    return json.loads(_frozen('documents','docs/data/HOK_KOREAN_STATE_SPLIT_MAPPING.json',lock()['mapping_sha256']).decode('utf-8'))

def state_outputs() -> dict[str,bytes]:
    result={}
    for parent in split_spec()['parents']:
        for child in parent['children']:
            relative=child['file']
            state_id=state_mapping().get(child['id'],child['id'])
            parent_id=state_mapping().get(parent['old_id'],parent['old_id'])
            template=compat_before('history/states/'+STATE_NAMES[parent_id])
            newline=b'\r\n' if b'\r\n' in template else b'\n'
            data=remap(read_after(relative)).replace(b'\r\n',b'\n').replace(b'\n',newline)
            # Keep logical name keys independent of state scope numbers.
            wanted=child['name_key'].encode()
            data,n=re.subn(rb'(?m)^(\s*name\s*=\s*)"[^"]+"',lambda m:m[1]+b'"'+wanted+b'"',data,count=1)
            if n!=1: raise ValueError(f'missing state name: {relative}')
            def hook(match):
                values=re.findall(rb'\d+',match[0])
                return match[0]+newline+b'\t\tadd_to_array = { state_victory_points = '+values[0]+b' }'
            if b'state_victory_points' in data: raise ValueError(f'unexpected donor VP array: {relative}')
            data=re.sub(rb'victory_points\s*=\s*\{[^{}]*\}',hook,data)
            result['history/states/'+STATE_NAMES[state_id]]=data
    return result

def _province_states(states: dict[str,bytes]) -> dict[int,int]:
    import build_rt56_map as geo
    effective={}
    for path in (RT56/'history/states').glob('*.txt'):
        state,provinces=geo.parse_state(path.read_bytes(),str(path));effective[state]=provinces
    for relative in lock()['compat_state_inputs']:
        state,provinces=geo.parse_state(compat_before(relative),relative);effective[state]=provinces
    for relative,data in states.items():
        state,provinces=geo.parse_state(data,relative);effective[state]=provinces
    owners={}
    for state,provinces in effective.items():
        for province in provinces:
            if province in owners: raise ValueError(f'duplicate effective province {province}')
            owners[province]=state
    return owners

def building_output(states: dict[str,bytes]) -> bytes:
    """Keep reviewed Korean placements; rebase every non-Korean host row."""
    import build_rt56_map as geo
    before=compat_before('map/buildings.txt')
    bitmap=compat_before('map/provinces.bmp')
    definition=compat_before('map/definition.csv')
    owner=_province_states(states)
    definitions=geo.parse_definition(definition)
    colors={(v[0],v[1],v[2]):p for p,v in definitions.items()}
    meta=geo.bmp_metadata(bitmap)
    target=KOREAN_AFTER|{1147}
    previous_targets=KOREAN_BEFORE|{1147}
    rows=geo.normalized_nonempty_lines(before)
    host=geo.normalized_nonempty_lines((RT56/'map/buildings.txt').read_bytes())
    host_rows=set(host)
    selected=[]
    for row in rows:
        if int(row.split(b';',1)[0]) not in previous_targets: continue
        fields,province=geo.sample_building_province(row,bitmap,colors,meta)
        destination=owner.get(province)
        if fields[1]==b'floating_harbor' and fields[6]!=b'0':
            destination=owner.get(PROVINCES.get(int(fields[6]),int(fields[6])),destination)
        if destination not in target:
            # Existing host floating-harbor rows can carry Korean parent IDs
            # while sampling distant provinces; leave those host bytes alone.
            if row in host_rows:
                continue
            raise ValueError(f'Korean placement moved outside target map: {row!r}, province {province}')
        fields[0]=str(destination).encode()
        selected.append(b';'.join(fields))
    # Add only the author's new display rows, never the donor global database.
    old=Counter(row.split(b';',1)[1] for row in geo.normalized_nonempty_lines(read_before('map/buildings.txt')))
    new_rows=[]
    adapted=0
    source_additions=0
    for row in geo.normalized_nonempty_lines(read_after('map/buildings.txt')):
        rest=row.split(b';',1)[1]
        if old[rest]: old[rest]-=1;continue
        source_additions+=1
        fields=row.split(b';')
        if int(fields[0]) not in {527,1028,1030,1031,1082,1083,*NEW_STATES}: continue
        mapped=_map_building_row(row)
        #20261107_kpopmodder: Move one new display anchor into the same Korean province under the preserved RT56 geometry.
        if mapped==b'1152;industrial_complex;4834.00;10.95;1372.50;4.24;0':
            mapped=b'1152;industrial_complex;4836.50;10.95;1372.50;4.24;0'
            adapted+=1
        # Reparented existing source rows are already covered by the prior port.
        rest=mapped.split(b';',1)[1]
        if any(existing.split(b';',1)[1]==rest for existing in selected): continue
        f,p=geo.sample_building_province(mapped,bitmap,colors,meta)
        if f[1]==b'floating_harbor' and f[6]!=b'0': p=PROVINCES.get(int(f[6]),int(f[6]))
        if owner.get(p)!=int(f[0]): raise ValueError(f'new display row wrong state: {mapped!r}; sampled province {p}, state {owner.get(p)}')
        if f[1] in {b'air_base',b'rocket_site_spawn'} and any(x.split(b';')[:2]==f[:2] for x in selected+new_rows):
            continue
        new_rows.append(mapped)
    # Host rows outside the restored Korean geometry remain current RT56 bytes.
    if adapted!=1: raise ValueError('reviewed Hamgyeongbuk display anchor changed')
    if source_additions!=172: raise ValueError(f'unreviewed donor display additions: {source_additions}')
    #20261107_kpopmodder: Retained RT56 Gyeongsang air/rocket sites lie in the northern child; restore only two audited southern source sites.
    southern_sites=(b'1086;air_base;4810.00;11.45;1239.00;4.32;0',
                    b'1086;rocket_site_spawn;4817.00;9.90;1237.00;4.79;0')
    source_rows=geo.normalized_nonempty_lines(read_after('map/buildings.txt'))
    for southern in southern_sites:
        if source_rows.count(southern)!=1:
            raise ValueError('reviewed South Gyeongsang source site changed')
        site=_map_building_row(southern);kind=site.split(b';')[1]
        if not any(r.split(b';')[:2]==[b'1148',kind] for r in selected+new_rows):
            fields,province=geo.sample_building_province(site,bitmap,colors,meta)
            if owner.get(province)!=1148 or definitions[province][3][4]!=b'land':
                raise ValueError('South Gyeongsang site is outside the child state')
            new_rows.append(site)
    selected_rest={r.split(b';',1)[1] for r in selected}
    kept=[]
    for row in host:
        fields,province=geo.sample_building_province(row,bitmap,colors,meta)
        linked=owner.get(int(fields[6])) if fields[1]==b'floating_harbor' and fields[6]!=b'0' else None
        if owner.get(province) in target or linked in target or row.split(b';',1)[1] in selected_rest:
            continue
        kept.append(row)
    merged=kept+selected+new_rows
    duplicates={row:count for row,count in Counter(merged).items() if count>1}
    inherited=Counter(host)
    introduced={row:count for row,count in duplicates.items() if count>inherited[row]}
    if introduced: raise ValueError(f'new duplicate merged building row: {list(introduced.items())[:5]}')
    missing=geo.coastal_without_naval_base_spawn(merged,bitmap,definition)
    baseline=geo.coastal_without_naval_base_spawn(host,(RT56/'map/provinces.bmp').read_bytes(),(RT56/'map/definition.csv').read_bytes())
    if missing-baseline: raise ValueError(f'new missing coastal spawn {sorted(missing-baseline)}')
    for kind,required in [(b'air_base',target),(b'rocket_site_spawn',KOREAN_AFTER-{1146})]:
        counts=Counter(int(r.split(b';')[0]) for r in merged if r.split(b';')[1]==kind)
        bad={s:counts[s] for s in required if counts[s]!=1}
        if bad: raise ValueError(f'state-split site count {kind!r}: {bad}')
    return geo.join_rt_lines(merged,False)

def verify_inputs() -> None:
    config=lock()
    for name,record in config['sources'].items():
        read_after(name)
        if 'before_sha256' in record: read_before(name)
    for name in config['compat_inputs']: compat_before(name)
    for key,record in config['current_inputs'].items():
        label,relative=key.split('/',1)
        path=(RT56 if label=='rt56' else VANILLA)/relative
        actual=sha(path.read_bytes())
        if actual!=record['sha256']:
            from rt56_host_update import approved_input_transition
            if not approved_input_transition(label,relative,record['sha256'],actual):
                raise ValueError(f'current host/schema drift: {key}')
    acf=(RT56.parents[2]/'appworkshop_394360.acf').read_text(encoding='utf-8-sig')
    entries=re.findall(r'"820260968"\s*\{([^}]+)\}',acf)
    manifests=[m for entry in entries for m in re.findall(r'"(?:latest_)?manifest"\s*"(\d+)\s*"',entry)]
    if len(manifests)<2 or any(m!=config['workshop_manifest'] for m in manifests):
        from rt56_host_update import approved_manifest_transition
        if not approved_manifest_transition(config['workshop_manifest'],manifests):
            raise ValueError('RT56 installed/latest Workshop manifest drift')
    for p in (RT56/'history/states').glob('*.txt'):
        match=re.search(rb'(?m)^\s*id\s*=\s*(\d+)',p.read_bytes())
        if match and int(match[1]) in NEW_STATES.values(): raise ValueError(f'new Korean state ID occupied by RT56: {p}')

