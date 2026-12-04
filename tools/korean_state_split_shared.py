#!/usr/bin/env python3
#20261203_kpopmodder: Keep the korean_state_split_shared CLI/import contract while composing responsibility sources.
"""Compatibility entry point; edit the indexed sources under tools/hok_rt56/layers/korean_state_split_shared/."""
from hok_rt56.compat import load_sections as _hok_load_sections

_hok_load_sections(globals(), (
    'layers/korean_state_split_shared/contracts.py',
    'layers/korean_state_split_shared/script_parser.py',
    'layers/korean_state_split_shared/condition_queries.py',
    'layers/korean_state_split_shared/regional_groups.py',
    'layers/korean_state_split_shared/regional_scopes.py',
    'layers/korean_state_split_shared/shared_transform.py',
    'layers/korean_state_split_shared/historical_view.py',
    'layers/korean_state_split_shared/host_rebase.py',
    'layers/korean_state_split_shared/host_inputs.py',
))
del _hok_load_sections
