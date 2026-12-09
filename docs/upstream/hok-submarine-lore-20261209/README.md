# 2026-12-09 naval procurement narrative inputs

This capsule preserves one selected description update, `kor_events.5.d`, from read-only `C:\hoi\hearts_of_korea`. During capture the source was `c196e2478f3b87a9fba388e1de237ad531fbf468` with nine uncommitted files. Those changes were subsequently committed externally as `8847671d58b9f40c46fd43b2cdaa6147b306d3a2`. All nine selected files retained the same size and SHA-256; the new lore layer pins that clean commit. The earlier hundred-submarine capsule and its original working-tree provenance remain unchanged.

Before reviewing, editing, regenerating or validating this layer, read the [implementation and actual verification record](../../implementation/2026-12-09-korean-submarine-lore-port.md), [editable-source guide](../../HOK_RUNTIME_SOURCE_LAYOUT.md), [localisation skill](../../skills/hok-rt56-localisation-review/SKILL.md) and [change-coverage procedure](../../HOK_CHANGE_COVERAGE_REVIEW.md). They distinguish source checks from actual UI/effects/saves and do not authorise a new game run, settings change or publication.

| Location | Maintained source role |
|---|---|
| `donor/` | Six exact selected inputs: two locale outputs, two headers, their shared country-event body and the donor incident record |
| `compat_before/` | Exact preceding compatibility outputs2, editable fragments4 and complete provenance ledger1, retained for deterministic generation and historical reversal |
| [translation/english-paragraph.txt](translation/english-paragraph.txt) | Newly translated and independently reviewed English insertion; existing English prose is retained |
| [source-manifest.json](source-manifest.json) | Selected input hashes, clean source commit/status, initial source revision, source-transition evidence reference and all thirty-eight preserved historical lock hashes |
| [source lock](../../../tools/hok_submarine_lore_lock.json) | One bilingual key, four fragments, two exact output byte contracts and two provenance rows |
| [successor tool](../../../tools/upstream_submarine_lore.py) | Six-file preflight before editing only four registered fragments, raw checks and exact path-scoped finalization/reversal |

The Korean insertion preserves the donor's account of purchases from Germany, a decade of cooperation, recent refits/standardisation and continuing costs. Its ten-year period remains; no fixed ship count is added. The separate English insertion translates the same meaning. Donor English-channel Korean prose is not copied over the compatibility port's English text, and the external English translation repository remains read-only.

`--apply-sources` checks both current output files and all four source fragments against their exact known predecessors/finals, then writes fragments only. `build_runtime.py --write` assembles the two existing output paths; `--check` proves current raw bytes. The prior submarine layer delegates these two paths and the two-row provenance overlay to this terminal successor. Earlier lock files, source capsules, assembly manifest/baselines, gameplay and the hundred-submarine fleet are retained.

Current host manifest `8476489809038358872`, source-transition records, helpers, diagnostic copies and actual verification results are indexed under `C:\hoi\test\hok-rt56-submarine-lore-20261209-01\`. That directory is separate from this reproducible source capsule, the earlier hundred-submarine test directory and the active source cache. Runtime/UI, provider priority, event length and saves remain separate verification questions; use the implementation record for results actually observed.
