#!/usr/bin/env python3
#20261203_kpopmodder: Keep the korean_second_wave_geography CLI/import contract while composing responsibility sources.
"""Compatibility entry point; edit the indexed sources under tools/hok_rt56/layers/korean_second_wave_geography/."""
from hok_rt56.compat import load_sections as _hok_load_sections

_hok_load_sections(globals(), (
    'layers/korean_second_wave_geography/contracts.py',
    'layers/korean_second_wave_geography/input_contracts.py',
    'layers/korean_second_wave_geography/focus_geography.py',
    'layers/korean_second_wave_geography/decision_geography.py',
    'layers/korean_second_wave_geography/localisation_geography.py',
    'layers/korean_second_wave_geography/transform_entry.py',
    'layers/korean_second_wave_geography/self_checks.py',
    'layers/korean_second_wave_geography/command_line.py',
))
del _hok_load_sections

if __name__ == "__main__":
    raise SystemExit(main())
