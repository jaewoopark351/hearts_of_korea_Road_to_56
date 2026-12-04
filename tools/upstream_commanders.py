#!/usr/bin/env python3
#20261203_kpopmodder: Keep the upstream_commanders CLI/import contract while composing responsibility sources.
"""Compatibility entry point; edit the indexed sources under tools/hok_rt56/layers/upstream_commanders/."""
from hok_rt56.compat import load_sections as _hok_load_sections

_hok_load_sections(globals(), (
    'layers/upstream_commanders/contracts.py',
    'layers/upstream_commanders/input_contracts.py',
    'layers/upstream_commanders/script_editing.py',
    'layers/upstream_commanders/character_transforms.py',
    'layers/upstream_commanders/unlock_transforms.py',
    'layers/upstream_commanders/output_composition.py',
    'layers/upstream_commanders/historical_view.py',
    'layers/upstream_commanders/finalization.py',
    'layers/upstream_commanders/output_protection.py',
    'layers/upstream_commanders/ledger_rows.py',
    'layers/upstream_commanders/command_line.py',
))
del _hok_load_sections

if __name__ == '__main__': raise SystemExit(main())
