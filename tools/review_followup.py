#!/usr/bin/env python3
#20261203_kpopmodder: Keep the review_followup CLI/import contract while composing responsibility sources.
"""Compatibility entry point; edit the indexed sources under tools/hok_rt56/layers/review_followup/."""
from hok_rt56.compat import load_sections as _hok_load_sections

_hok_load_sections(globals(), (
    'layers/review_followup/contracts.py',
    'layers/review_followup/input_contracts.py',
    'layers/review_followup/output_composition.py',
    'layers/review_followup/historical_view.py',
    'layers/review_followup/finalization.py',
    'layers/review_followup/output_protection.py',
    'layers/review_followup/ledger_rows.py',
    'layers/review_followup/command_line.py',
))
del _hok_load_sections

if __name__ == '__main__':
    raise SystemExit(main())
