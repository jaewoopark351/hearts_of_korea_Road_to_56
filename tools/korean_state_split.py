#!/usr/bin/env python3
#20261203_kpopmodder: Keep the korean_state_split CLI/import contract while composing responsibility sources.
"""Compatibility entry point; edit the indexed sources under tools/hok_rt56/layers/korean_state_split/."""
from hok_rt56.compat import load_sections as _hok_load_sections

_hok_load_sections(globals(), (
    'layers/korean_state_split/contracts.py',
    'layers/korean_state_split/historical_view.py',
    'layers/korean_state_split/finalization.py',
    'layers/korean_state_split/geographic_editing.py',
    'layers/korean_state_split/state_history.py',
    'layers/korean_state_split/output_composition.py',
))
del _hok_load_sections

if __name__=='__main__': raise SystemExit(main())
