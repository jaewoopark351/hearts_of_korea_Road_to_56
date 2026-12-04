#!/usr/bin/env python3
#20261203_kpopmodder: Keep the upstream_democratic_support CLI/import contract while composing responsibility sources.
"""Compatibility entry point; edit the indexed sources under tools/hok_rt56/layers/upstream_democratic_support/."""
from hok_rt56.compat import load_sections as _hok_load_sections

_hok_load_sections(globals(), (
    'layers/upstream_democratic_support/contracts.py',
    'layers/upstream_democratic_support/input_contracts.py',
    'layers/upstream_democratic_support/script_queries.py',
    'layers/upstream_democratic_support/target_regions.py',
    'layers/upstream_democratic_support/localisation.py',
    'layers/upstream_democratic_support/focus_transforms.py',
    'layers/upstream_democratic_support/output_composition.py',
    'layers/upstream_democratic_support/historical_view.py',
    'layers/upstream_democratic_support/finalization.py',
    'layers/upstream_democratic_support/output_protection.py',
    'layers/upstream_democratic_support/ledger_rows.py',
    'layers/upstream_democratic_support/command_line.py',
))
del _hok_load_sections

if __name__ == '__main__': raise SystemExit(main())
