#!/usr/bin/env python3
#20261203_kpopmodder: Keep the upstream_cndp CLI/import contract while composing responsibility sources.
"""Compatibility entry point; edit the indexed sources under tools/hok_rt56/layers/upstream_cndp/."""
from hok_rt56.compat import load_sections as _hok_load_sections

_hok_load_sections(globals(), (
    'layers/upstream_cndp/contracts.py',
    'layers/upstream_cndp/script_queries.py',
    'layers/upstream_cndp/geographic_projection.py',
    'layers/upstream_cndp/project_definition.py',
    'layers/upstream_cndp/decision_transforms.py',
    'layers/upstream_cndp/focus_transforms.py',
    'layers/upstream_cndp/history_transforms.py',
    'layers/upstream_cndp/transform_entry.py',
    'layers/upstream_cndp/localisation.py',
    'layers/upstream_cndp/owner_additions.py',
))
del _hok_load_sections
