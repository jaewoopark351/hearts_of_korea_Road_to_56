# 2026-12-09 Korean hundred-submarine reinforcement inputs

This capsule preserves the selected update from read-only `C:\hoi\hearts_of_korea`, HEAD `c196e2478f3b87a9fba388e1de237ad531fbf468` plus its four uncommitted files. It is an intentional HOK starting-force increase: the reinforcement fleet changes from fifty boats in 20/20/10 task forces to one hundred boats in five twenty-boat task forces. Existing delivery flags, equipment, technologies and the first fifty ships remain unchanged.

Before reviewing, editing, regenerating or validating this layer, read the [implementation and verification record](../../implementation/2026-12-09-korean-submarine-reinforcement-port.md), [editable-source guide](../../HOK_RUNTIME_SOURCE_LAYOUT.md), [change-coverage procedure](../../HOK_CHANGE_COVERAGE_REVIEW.md), [state-reference skill](../../skills/hok-rt56-state-reference-review/SKILL.md) and [localisation review skill](../../skills/hok-rt56-localisation-review/SKILL.md). These records do not authorise a new game run, settings changes or publication.

| Location | Audited source role |
|---|---|
| `donor/` | Three exact donor runtime inputs and the donor's submarine incident record; donor runtime/UI observations remain source-specific history |
| `compat_before/` | Three exact preceding compatibility outputs and the full preceding integration ledger, retained as deterministic generation and reversal inputs |
| [source-manifest.json](source-manifest.json) | Donor HEAD/status, selected input hashes, compatibility base, current host fingerprint reference and the thirty-seven preserved historical lock hashes |
| [new lock](../../../tools/hok_submarine_update_lock.json) | Exact source/predecessor/final byte inventory, three outputs and bounded provenance scope |
| [successor tool](../../../tools/upstream_submarine_update.py) | Three-file preflight/apply, independent raw output verification and exact historical/ledger transformations |

The tool retains each existing dated compatibility attribution line and appends the selected donor file bytes. Both OOBs remain direct engine definitions outside `src/runtime_manifest.json`. The current terminal Manchurian English layer delegates these three paths and the three-row ledger overlay to this successor; earlier generators still check their original fifty-boat snapshots. Historical locks, capsules, assembly baselines and normal file reads are unchanged.

Current RT56 manifest `8476489809038358872` differs from the preceding December source's `5733458096425594575`. This update checks the current related equipment definitions and collisions without resealing earlier host pins or claiming a complete RT56 rebase. The current host fingerprint and diagnostic helpers/reports are under `C:\hoi\test\hok-rt56-submarines-100-20261209-01\`; they are distinct from this maintained source capsule and the separate active source cache.

The result is an additional one hundred submarines when the existing eligible/not-granted startup path runs. Saves that already received the earlier fifty boats are not granted another fifty automatically. Source and synthetic contract checks do not establish actual engine delivery, UI, save/load, long-term AI or multiplayer behaviour; see the implementation record for the checks actually performed.
