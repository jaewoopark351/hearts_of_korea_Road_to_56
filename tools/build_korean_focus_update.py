#!/usr/bin/env python3
#20261203_kpopmodder: Keep the build_korean_focus_update CLI/import contract while composing responsibility sources.
"""Compatibility entry point; edit the indexed sources under tools/hok_rt56/builders/build_korean_focus_update/."""
from hok_rt56.compat import load_sections as _hok_load_sections

_hok_load_sections(globals(), (
    'builders/build_korean_focus_update/contracts.py',
    'builders/build_korean_focus_update/input_contracts.py',
    'builders/build_korean_focus_update/focus_rewards.py',
    'builders/build_korean_focus_update/icon_references.py',
    'builders/build_korean_focus_update/output_composition.py',
    'builders/build_korean_focus_update/output_protection.py',
    'builders/build_korean_focus_update/output_io.py',
    'builders/build_korean_focus_update/command_line.py',
))
del _hok_load_sections

if __name__ == "__main__":
    raise SystemExit(main())
