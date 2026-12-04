#!/usr/bin/env python3
#20261203_kpopmodder: Keep the source_snapshot CLI/import contract while composing responsibility sources.
"""Compatibility entry point; edit the indexed sources under tools/hok_rt56/sources/source_snapshot/."""
from hok_rt56.compat import load_sections as _hok_load_sections

_hok_load_sections(globals(), (
    'sources/source_snapshot/contracts.py',
    'sources/source_snapshot/historical_view.py',
    'sources/source_snapshot/focus_tooltips.py',
    'sources/source_snapshot/focus_prerequisites.py',
    'sources/source_snapshot/royal_policy.py',
    'sources/source_snapshot/civic_policy.py',
    'sources/source_snapshot/material_cycle_sources.py',
    'sources/source_snapshot/localisation_sources.py',
    'sources/source_snapshot/prose_sources.py',
    'sources/source_snapshot/policy_sources.py',
    'sources/source_snapshot/artwork_sources.py',
    'sources/source_snapshot/base_sources.py',
    'sources/source_snapshot/second_wave_sources.py',
    'sources/source_snapshot/shipbuilding_sources.py',
    'sources/source_snapshot/feature_sources.py',
    'sources/source_snapshot/democratic_layout_sources.py',
    'sources/source_snapshot/prospecting_sources.py',
    'sources/source_snapshot/english_sources.py',
    'sources/source_snapshot/command_line.py',
))
del _hok_load_sections

if __name__ == "__main__":
    raise SystemExit(main())
