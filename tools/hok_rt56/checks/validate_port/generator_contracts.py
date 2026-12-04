#20261203_kpopmodder: Preserve validate_port generator contracts in the legacy public namespace.
def run_generator_checks(result: Validation) -> None:
    #20261011_kpopmodder: Pass the explicit scoped-mode arguments without weakening existing generator checks.
    for label, script, *modes in GENERATOR_CHECKS:
        completed = subprocess.run(
            [sys.executable, "-B", str(ROOT / "tools" / script), *modes],
            cwd=ROOT,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            check=False,
        )
        if completed.returncode == 0:
            result.passed(f"{label}: reproducible output matches pinned sources")
            continue
        detail = (completed.stderr or completed.stdout).strip().splitlines()
        tail = " | ".join(detail[-4:]) if detail else "no diagnostic output"
        result.error(f"{label} check failed (exit {completed.returncode}): {tail}")


