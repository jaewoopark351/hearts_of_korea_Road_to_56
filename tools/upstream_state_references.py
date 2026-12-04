#!/usr/bin/env python3
#20261203_kpopmodder: Keep the upstream_state_references CLI/import contract while composing responsibility sources.
"""Compatibility entry point; edit the indexed sources under tools/hok_rt56/layers/upstream_state_references/."""
from hok_rt56.compat import load_sections as _hok_load_sections

_hok_load_sections(globals(), (
    'layers/upstream_state_references/contracts.py',
    'layers/upstream_state_references/input_contracts.py',
    'layers/upstream_state_references/script_editing.py',
    'layers/upstream_state_references/regional_expansion.py',
    'layers/upstream_state_references/decision_targets.py',
    'layers/upstream_state_references/focus_targets.py',
    'layers/upstream_state_references/event_targets.py',
    'layers/upstream_state_references/border_targets.py',
    'layers/upstream_state_references/host_effects.py',
    'layers/upstream_state_references/transform_entry.py',
    'layers/upstream_state_references/owner_additions.py',
))
del _hok_load_sections
