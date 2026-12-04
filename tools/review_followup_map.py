#!/usr/bin/env python3
#20261203_kpopmodder: Keep the review_followup_map CLI/import contract while composing responsibility sources.
"""Compatibility entry point; edit the indexed sources under tools/hok_rt56/layers/review_followup_map/."""
from hok_rt56.compat import load_sections as _hok_load_sections

_hok_load_sections(globals(), (
    'layers/review_followup_map/contracts.py',
    'layers/review_followup_map/building_transform.py',
))
del _hok_load_sections
