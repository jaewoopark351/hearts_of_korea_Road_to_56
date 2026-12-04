#!/usr/bin/env python3
#20261203_kpopmodder: Keep the upstream_industry_update CLI/import contract while composing responsibility sources.
"""Compatibility entry point; edit the indexed sources under tools/hok_rt56/layers/upstream_industry_update/."""
from hok_rt56.compat import load_sections as _hok_load_sections

_hok_load_sections(globals(), (
    'layers/upstream_industry_update/contracts.py',
    'layers/upstream_industry_update/fission_contracts.py',
    'layers/upstream_industry_update/input_contracts.py',
    'layers/upstream_industry_update/script_editing.py',
    'layers/upstream_industry_update/focus_transforms.py',
    'layers/upstream_industry_update/decision_transforms.py',
    'layers/upstream_industry_update/localisation_transforms.py',
    'layers/upstream_industry_update/output_composition.py',
    'layers/upstream_industry_update/historical_view.py',
    'layers/upstream_industry_update/finalization.py',
    'layers/upstream_industry_update/output_protection.py',
    'layers/upstream_industry_update/ledger_rows.py',
    'layers/upstream_industry_update/command_line.py',
))
del _hok_load_sections

if __name__ == '__main__':
    raise SystemExit(main())
