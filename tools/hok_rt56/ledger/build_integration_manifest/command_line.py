#20261203_kpopmodder: Preserve build_integration_manifest command line in the legacy public namespace.
def main() -> int:
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--apply", action="store_true")
    mode.add_argument("--check", action="store_true")
    scope = parser.add_mutually_exclusive_group()
    scope.add_argument("--documentation-only", action="store_true",
                       help="Refresh/check only AGENTS.md output_sha256; other rows are retained without validation")
    scope.add_argument("--resource-prospecting-only", action="store_true",
                       help="Refresh/check only the Korean prospecting and Sinarirang rows")
    scope.add_argument("--state-split-only", action="store_true",
                       help="Replay only the pinned Korean state-split rows over the frozen pre-split ledger")
    args = parser.parse_args()

    if args.state_split_only:
        expected = build_state_split_csv()
        summary = "Korean state split: reviewed runtime outputs; unrelated historical rows retained byte-for-byte"
    elif args.documentation_only:
        expected = build_documentation_csv()
        summary = "documentation-only: AGENTS.md output_sha256; other rows retained without validation"
    elif args.resource_prospecting_only:
        expected = build_prospecting_csv()
        summary = "Korean prospecting: six additions, one focus notice and Sinarirang; other rows retained without validation"
    else:
        expected, counts, collisions = build_csv()
        classes = ", ".join(f"{key}={counts[key]}" for key in sorted(counts))
        summary = f"files={sum(counts.values())} collisions={collisions} {classes}"
    current = OUTPUT.read_bytes() if OUTPUT.is_file() else None
    if current == expected:
        print(f"unchanged {OUTPUT.relative_to(REPO_ROOT).as_posix()} {sha256(OUTPUT)}")
    elif args.apply:
        OUTPUT.parent.mkdir(parents=True, exist_ok=True)
        temporary = OUTPUT.with_name(OUTPUT.name + ".tmp")
        temporary.write_bytes(expected)
        temporary.replace(OUTPUT)
        print(f"written   {OUTPUT.relative_to(REPO_ROOT).as_posix()} {sha256(OUTPUT)}")
    else:
        print(f"mismatch  {OUTPUT.relative_to(REPO_ROOT).as_posix()}")
        return 1
    print(summary)
    return 0


