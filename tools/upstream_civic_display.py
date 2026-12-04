#!/usr/bin/env python3
#20261203_kpopmodder: Keep the upstream_civic_display CLI/import contract while composing responsibility sources.
"""Compatibility entry point; edit the indexed sources under tools/hok_rt56/layers/upstream_civic_display/."""
from hok_rt56.compat import load_sections as _hok_load_sections

_hok_load_sections(globals(), (
    'layers/upstream_civic_display/contracts.py',
    'layers/upstream_civic_display/recovery_display.py',
    'layers/upstream_civic_display/path_contracts.py',
    'layers/upstream_civic_display/script_editing.py',
    'layers/upstream_civic_display/source_replay.py',
    'layers/upstream_civic_display/localisation.py',
    'layers/upstream_civic_display/transform_entry.py',
    'layers/upstream_civic_display/owner_additions.py',
))
del _hok_load_sections
