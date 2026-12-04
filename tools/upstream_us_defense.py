#!/usr/bin/env python3
#20261203_kpopmodder: Keep the upstream_us_defense CLI/import contract while composing responsibility sources.
"""Compatibility entry point; edit the indexed sources under tools/hok_rt56/layers/upstream_us_defense/."""
from hok_rt56.compat import load_sections as _hok_load_sections

_hok_load_sections(globals(), (
    'layers/upstream_us_defense/contracts.py',
    'layers/upstream_us_defense/input_contracts.py',
    'layers/upstream_us_defense/script_queries.py',
    'layers/upstream_us_defense/focus_transforms.py',
    'layers/upstream_us_defense/event_transforms.py',
    'layers/upstream_us_defense/output_composition.py',
    'layers/upstream_us_defense/historical_view.py',
    'layers/upstream_us_defense/finalization.py',
    'layers/upstream_us_defense/output_protection.py',
    'layers/upstream_us_defense/ledger_rows.py',
    'layers/upstream_us_defense/command_line.py',
))
del _hok_load_sections

if __name__ == '__main__': raise SystemExit(main())
