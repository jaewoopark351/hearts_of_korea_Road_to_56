#20261203_kpopmodder: Preserve korean_equipment_localisation command line in the legacy public namespace.
def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--check', action='store_true')
    mode.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    try:
        outputs = build_outputs()
        preflight(outputs)
        pending = [(ROOT / name, data) for name, data in outputs.items()
                   if not (ROOT / name).is_file() or (ROOT / name).read_bytes() != data]
        superseded = [(ROOT / name, record) for name, record in lock()['superseded_outputs'].items() if (ROOT / name).exists()]
        if not args.apply and (pending or superseded):
            raise ValueError('equipment override filenames differ from the registered candidate; missing=' +
                             ', '.join(str(path) for path,_ in pending) + '; superseded=' +
                             ', '.join(str(path) for path,_ in superseded))
        for path, data in pending:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
        for path, record in superseded:
            raw = path.read_bytes()
            if sha(raw) != record['sha256'] or len(raw) != record['size']:
                raise ValueError(f'superseded equipment output changed before retirement: {path}')
            path.unlink()
        print(f'PASS equipment localisation: English17 names, Korean1308 keys with17 KOR values changed and1291 non-KOR raw records preserved, and exact dependency descriptor; 13 bounded duplicate pairs, 3 preserved guards; {len(pending)} written, {len(superseded)} exact predecessor files retired; source checks do not prove actual load order')
        return 0
    except (ValueError, KeyError, FileNotFoundError) as exc:
        print(f'ERROR: {exc}', file=sys.stderr)
        return 1


