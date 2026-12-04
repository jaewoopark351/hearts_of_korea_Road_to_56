#!/usr/bin/env python3
#20261203_kpopmodder: Keep the english_terminology CLI/import contract while composing responsibility sources.
"""Compatibility entry point; edit the indexed sources under tools/hok_rt56/layers/english_terminology/."""
from hok_rt56.compat import load_sections as _hok_load_sections

_hok_load_sections(globals(), (
    'layers/english_terminology/contracts.py',
    'layers/english_terminology/input_contracts.py',
    'layers/english_terminology/terminology_outputs.py',
    'layers/english_terminology/historical_view.py',
    'layers/english_terminology/finalization.py',
    'layers/english_terminology/output_protection.py',
    'layers/english_terminology/ledger_rows.py',
    'layers/english_terminology/command_line.py',
))
del _hok_load_sections

if __name__ == '__main__':
    raise SystemExit(main())
