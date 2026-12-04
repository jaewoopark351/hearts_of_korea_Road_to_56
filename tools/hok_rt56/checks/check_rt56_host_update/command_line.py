#20261203_kpopmodder: Preserve check_rt56_host_update command line in the legacy public namespace.
def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="read actual files and the physical target host; never write files")
    args = parser.parse_args()
    if not args.check:
        parser.error("--check is required")
    results = inspect_payloads()
    counts = Counter(row["status"] for row in results)
    for row in results:
        if row["status"] != "PASS":
            print(f"{row['status']} {row['check']}: {row['detail']}")
    print(f"Independent RT56 host source checks: {counts['PASS']} PASS / {counts['FAIL']} FAIL / {counts['UNVERIFIED']} runtime UNVERIFIED")
    print("The four source merges do not establish engine, UI, effect or save compatibility.")
    return int(bool(counts["FAIL"]))


