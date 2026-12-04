#!/usr/bin/env python3
#20261203_kpopmodder: Keep the build_east_asia_overrides CLI/import contract while composing responsibility sources.
"""Compatibility entry point; edit the indexed sources under tools/hok_rt56/builders/build_east_asia_overrides/."""
from hok_rt56.compat import load_sections as _hok_load_sections

_hok_load_sections(globals(), (
    'builders/build_east_asia_overrides/contracts.py',
    'builders/build_east_asia_overrides/input_contracts.py',
    'builders/build_east_asia_overrides/text_encoding.py',
    'builders/build_east_asia_overrides/script_editing.py',
    'builders/build_east_asia_overrides/japanese_triggers.py',
    'builders/build_east_asia_overrides/japanese_events.py',
    'builders/build_east_asia_overrides/japanese_decisions.py',
    'builders/build_east_asia_overrides/chinese_focus.py',
    'builders/build_east_asia_overrides/startup_hooks.py',
    'builders/build_east_asia_overrides/chinese_events.py',
    'builders/build_east_asia_overrides/japanese_focus.py',
    'builders/build_east_asia_overrides/japanese_history.py',
    'builders/build_east_asia_overrides/japanese_units.py',
    'builders/build_east_asia_overrides/foreign_peace_ai.py',
    'builders/build_east_asia_overrides/output_composition.py',
    'builders/build_east_asia_overrides/output_protection.py',
    'builders/build_east_asia_overrides/command_line.py',
))
del _hok_load_sections

if __name__ == "__main__":
    raise SystemExit(main())
