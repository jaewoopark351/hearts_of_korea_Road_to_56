# 2026-12-10 Korean submarine history-migration inputs

This capsule preserves selected inputs from read-only `C:\hoi\hearts_of_korea`, HEAD `8847671d58b9f40c46fd43b2cdaa6147b306d3a2` plus its five uncommitted files. The selected update moves the existing reinforcement technologies and `Type VII-K Class 1936` designs from the startup helper into country history. The hundred-boat fleet, ship settings, delivery flags and callers are retained.

Before reviewing, editing, regenerating or validating this layer, read the [implementation and verification record](../../implementation/2026-12-10-korean-submarine-history-port.md), [editable-source guide](../../HOK_RUNTIME_SOURCE_LAYOUT.md), [change-coverage procedure](../../HOK_CHANGE_COVERAGE_REVIEW.md), [preceding hundred-boat record](../../implementation/2026-12-09-korean-submarine-reinforcement-port.md) and [preceding lore record](../../implementation/2026-12-09-korean-submarine-lore-port.md). Recorded source checks do not establish engine registration, production-list highlighting, actual delivery or save compatibility.

| Location | Audited role |
|---|---|
| `donor/` | Nine selected donor inputs: two editable history fragments, the generated country history, deployment effect, incident record, two preserved OOBs, normal-start callback and great-power helper. Donor runtime observations remain source-specific history |
| `compat_before/` | Five exact preceding inputs: two history fragments, two runtime outputs and the integration ledger |
| [source-manifest.json](source-manifest.json) | Exact selected paths, hashes, donor working-tree provenance, compatibility baseline and host/source-preservation references |
| [successor lock](../../../tools/hok_submarine_history_lock.json) | Two exact runtime outputs, two editable fragments, reviewed predecessors/final bytes, four preserved OOB/caller hashes and bounded provenance scope |
| [successor tool](../../../tools/upstream_submarine_history.py) | Scoped preflight/application, raw output/fragment verification, exact historical transformation and two-row ledger successor |

Country-history fragments006/008 remain the editable sources for `history/countries/KOR - Korea.txt`; the common runtime assembler creates that output without changing the manifest baseline. The deployment helper remains a direct definition. The new successor follows the lore layer and preserves the previous thirty-nine locks, capsules and ordinary file reads. Earlier generators continue to validate their own historical contracts rather than silently accepting new bytes.

The country history retains the existing RT56-specific corrections and eleven prior designs. The MTG/legacy technology and variant definitions are moved together; the helper retains eligible/not-granted checks, DLC-specific OOB loading and the granted flag after deployment. Neither already-delivered saves nor the previous fifty-boat saves receive a second grant through a new flag or migration.

Current RT56 manifest is `8476489809038358872`. Related host/schema evidence, baseline copies, diagnostic helpers and reports are under `C:\hoi\test\hok-rt56-submarine-history-20261210-01\`, separately from this maintained source capsule and the active source cache. The previous source paths and historical observations are retained in their original records.

Targeted verification completed with 93 source checks and 65 successor-contract checks, all passing. The overall validator reported **24 PASS / 0 WARNING / 88 ERROR, exit1**, so the full tree did not pass. Compared with the dated December9 record, the same88 error signatures remain; seven added/seven removed raw traceback messages reflect Python3.12/3.14 formatting differences. Existing source/input drift and inherited duplicate localisation remain outside this migration's scope. The final scope/preservation review passed; see the implementation record for the evidence and the historical comparison boundary. No new game run or production UI/save result is established by this capsule, and it is not a public release-package allowlist.
