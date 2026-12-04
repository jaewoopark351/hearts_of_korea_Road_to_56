#!/usr/bin/env python3
#20261203_kpopmodder: Keep the build_rt56_map CLI/import contract while composing responsibility sources.
"""Compatibility entry point; edit the indexed sources under tools/hok_rt56/builders/build_rt56_map/."""
from hok_rt56.compat import load_sections as _hok_load_sections

_hok_load_sections(globals(), (
    'builders/build_rt56_map/contracts.py',
    'builders/build_rt56_map/inputs_and_output_contract.py',
    'builders/build_rt56_map/province_definitions.py',
    'builders/build_rt56_map/province_bitmap.py',
    'builders/build_rt56_map/state_history.py',
    'builders/build_rt56_map/building_sites.py',
    'builders/build_rt56_map/building_merge.py',
    'builders/build_rt56_map/railways_and_supply.py',
    'builders/build_rt56_map/unit_positions.py',
    'builders/build_rt56_map/strategic_regions.py',
    'builders/build_rt56_map/effective_state_validation.py',
    'builders/build_rt56_map/map_reference_validation.py',
    'builders/build_rt56_map/output_composition.py',
    'builders/build_rt56_map/command_line.py',
))
del _hok_load_sections

if __name__ == "__main__":
    raise SystemExit(main())
