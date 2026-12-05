# 5 December 2026 English alignment inputs

Maintained reproducible source inputs for `tools/english_alignment.py`; these are not disposable test outputs. The lock is `tools/hok_english_alignment_lock.json`. Existing English import, terminology, content and photo sources and pins remain unchanged.

The selected current working-tree English translation supplies 122 values with identical Korean source text. One independently reviewed air-research tooltip uses the same wording with RT56 `STATE_1144` retained. The other 25 Korean-variant values remain unchanged. The 15 complete RT56 predecessors, relevant Korean/English inputs, 21 before/after editable fragments and preceding provenance ledger are pinned separately. `source-manifest.json` records their source roles.

Use `python -B tools/english_alignment.py --apply`, then `python -B tools/build_runtime.py --write`; use `--check` after assembly. `--ledger-apply` and `--ledger-check` manage only these 15 provenance rows. Historical reversal accepts only the exact verified final bytes; unknown edits are refused. Runtime checks and actual game UI are separate evidence.
