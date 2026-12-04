#!/usr/bin/env python3
#20261203_kpopmodder: Keep the prune_rt56_owned_files CLI/import contract while composing responsibility sources.
"""Compatibility entry point; edit the indexed sources under tools/hok_rt56/maintenance/prune_rt56_owned_files/."""
from hok_rt56.compat import load_sections as _hok_load_sections

_hok_load_sections(globals(), (
    'maintenance/prune_rt56_owned_files/contracts.py',
    'maintenance/prune_rt56_owned_files/command_line.py',
))
del _hok_load_sections

if __name__ == "__main__":
    raise SystemExit(main())
