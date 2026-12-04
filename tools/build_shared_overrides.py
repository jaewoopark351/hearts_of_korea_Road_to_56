#!/usr/bin/env python3
#20261203_kpopmodder: Keep the build_shared_overrides CLI/import contract while composing responsibility sources.
"""Compatibility entry point; edit the indexed sources under tools/hok_rt56/builders/build_shared_overrides/."""
from hok_rt56.compat import load_sections as _hok_load_sections

_hok_load_sections(globals(), (
    'builders/build_shared_overrides/contracts.py',
    'builders/build_shared_overrides/input_contracts.py',
    'builders/build_shared_overrides/script_editing.py',
    'builders/build_shared_overrides/additive_definitions.py',
    'builders/build_shared_overrides/intelligence_agencies.py',
    'builders/build_shared_overrides/shared_mio_and_medals.py',
    'builders/build_shared_overrides/bookmarks.py',
    'builders/build_shared_overrides/special_project_effects.py',
    'builders/build_shared_overrides/korean_decisions.py',
    'builders/build_shared_overrides/shared_characters.py',
    'builders/build_shared_overrides/output_composition.py',
    'builders/build_shared_overrides/output_io.py',
    'builders/build_shared_overrides/command_line.py',
))
del _hok_load_sections

if __name__ == "__main__":
    raise SystemExit(main())
