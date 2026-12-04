#!/usr/bin/env python3
#20261203_kpopmodder: Keep the korean_state_split_content CLI/import contract while composing responsibility sources.
"""Compatibility entry point; edit the indexed sources under tools/hok_rt56/layers/korean_state_split_content/."""
from hok_rt56.compat import load_sections as _hok_load_sections

_hok_load_sections(globals(), (
    'layers/korean_state_split_content/contracts.py',
    'layers/korean_state_split_content/path_contracts.py',
    'layers/korean_state_split_content/script_editing.py',
    'layers/korean_state_split_content/english_industry.py',
    'layers/korean_state_split_content/transform_entry.py',
    'layers/korean_state_split_content/owner_additions.py',
    'layers/korean_state_split_content/localisation_outputs.py',
))
del _hok_load_sections
