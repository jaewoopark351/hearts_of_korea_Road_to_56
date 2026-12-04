#!/usr/bin/env python3
#20261203_kpopmodder: Keep the rt56_host_update CLI/import contract while composing responsibility sources.
"""Compatibility entry point; edit the indexed sources under tools/hok_rt56/layers/rt56_host_update/."""
from hok_rt56.compat import load_sections as _hok_load_sections

_hok_load_sections(globals(), (
    'layers/rt56_host_update/contracts.py',
    'layers/rt56_host_update/input_contracts.py',
    'layers/rt56_host_update/manifest_contracts.py',
    'layers/rt56_host_update/historical_view.py',
    'layers/rt56_host_update/host_transforms.py',
    'layers/rt56_host_update/output_composition.py',
    'layers/rt56_host_update/finalization.py',
    'layers/rt56_host_update/output_protection.py',
    'layers/rt56_host_update/input_verification.py',
    'layers/rt56_host_update/ledger_rows.py',
    'layers/rt56_host_update/command_line.py',
))
del _hok_load_sections

if __name__ == '__main__':
    raise SystemExit(main())
