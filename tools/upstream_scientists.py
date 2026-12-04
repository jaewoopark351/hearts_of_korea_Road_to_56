#!/usr/bin/env python3
#20261203_kpopmodder: Keep the upstream_scientists CLI/import contract while composing responsibility sources.
"""Compatibility entry point; edit the indexed sources under tools/hok_rt56/layers/upstream_scientists/."""
from hok_rt56.compat import load_sections as _hok_load_sections

_hok_load_sections(globals(), (
    'layers/upstream_scientists/contracts.py',
    'layers/upstream_scientists/input_contracts.py',
    'layers/upstream_scientists/name_sources.py',
    'layers/upstream_scientists/name_exclusions.py',
    'layers/upstream_scientists/operative_sources.py',
    'layers/upstream_scientists/portrait_sources.py',
    'layers/upstream_scientists/portrait_validation.py',
    'layers/upstream_scientists/output_composition.py',
    'layers/upstream_scientists/historical_view.py',
    'layers/upstream_scientists/finalization.py',
    'layers/upstream_scientists/output_protection.py',
    'layers/upstream_scientists/ledger_rows.py',
    'layers/upstream_scientists/command_line.py',
))
del _hok_load_sections

if __name__ == "__main__":
    raise SystemExit(main())
