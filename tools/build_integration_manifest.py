#!/usr/bin/env python3
#20261203_kpopmodder: Keep the build_integration_manifest CLI/import contract while composing responsibility sources.
"""Compatibility entry point; edit the indexed sources under tools/hok_rt56/ledger/build_integration_manifest/."""
from hok_rt56.compat import load_sections as _hok_load_sections

_hok_load_sections(globals(), (
    'ledger/build_integration_manifest/contracts.py',
    'ledger/build_integration_manifest/classification_contracts.py',
    'ledger/build_integration_manifest/historical_payloads.py',
    'ledger/build_integration_manifest/source_classification.py',
    'ledger/build_integration_manifest/host_provenance.py',
    'ledger/build_integration_manifest/runtime_rows.py',
    'ledger/build_integration_manifest/documentation_rows.py',
    'ledger/build_integration_manifest/prospecting_rows.py',
    'ledger/build_integration_manifest/state_split_rows.py',
    'ledger/build_integration_manifest/command_line.py',
    'ledger/build_integration_manifest/refactor_transition.py',
))
del _hok_load_sections

if __name__ == "__main__":
    raise SystemExit(main())
