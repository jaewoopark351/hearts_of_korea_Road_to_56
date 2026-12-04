#20261203_kpopmodder: Preserve check_upstream_content command line in the legacy public namespace.
def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="inspect actual runtime files; never write outputs")
    args = parser.parse_args()
    if not args.check:
        parser.error("--check is required; this tool never builds or repairs files")
    results = inspect_payloads()
    counts = Counter(r["status"] for r in results)
    for result in results:
        if result["status"] != "PASS":
            print(f"{result['status']} {result['check']}: {result['detail']}")
    print(f"Independent upstream source checks: {counts['PASS']} PASS / {counts['FAIL']} FAIL / {counts['UNVERIFIED']} runtime UNVERIFIED")
    print("Static source inspection only; UI, executed effects, elapsed periods and saves require separate evidence.")
    return 1 if counts["FAIL"] else 0


