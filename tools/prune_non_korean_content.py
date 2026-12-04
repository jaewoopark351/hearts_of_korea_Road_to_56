#!/usr/bin/env python3
#20261203_kpopmodder: Keep the prune_non_korean_content CLI/import contract while composing responsibility sources.
"""Compatibility entry point; edit the indexed sources under tools/hok_rt56/maintenance/prune_non_korean_content/."""
from hok_rt56.compat import load_sections as _hok_load_sections

_hok_load_sections(globals(), (
    'maintenance/prune_non_korean_content/contracts.py',
    'maintenance/prune_non_korean_content/input_contracts.py',
    'maintenance/prune_non_korean_content/script_editing.py',
    'maintenance/prune_non_korean_content/shared_definitions.py',
    'maintenance/prune_non_korean_content/music_registry.py',
    'maintenance/prune_non_korean_content/event_presentation.py',
    'maintenance/prune_non_korean_content/localisation_pruning.py',
    'maintenance/prune_non_korean_content/output_composition.py',
    'maintenance/prune_non_korean_content/path_protection.py',
    'maintenance/prune_non_korean_content/command_line.py',
))
del _hok_load_sections

if __name__ == "__main__":
    raise SystemExit(main())
