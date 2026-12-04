#!/usr/bin/env python3
#20261203_kpopmodder: Keep the review_followup_content CLI/import contract while composing responsibility sources.
"""Compatibility entry point; edit the indexed sources under tools/hok_rt56/layers/review_followup_content/."""
from hok_rt56.compat import load_sections as _hok_load_sections

_hok_load_sections(globals(), (
    'layers/review_followup_content/contracts.py',
    'layers/review_followup_content/path_contracts.py',
    'layers/review_followup_content/numeric_effects.py',
    'layers/review_followup_content/numeric_localisation.py',
    'layers/review_followup_content/transform_entry.py',
))
del _hok_load_sections
