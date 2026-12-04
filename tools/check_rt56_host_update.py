#!/usr/bin/env python3
#20261203_kpopmodder: Keep the check_rt56_host_update CLI/import contract while composing responsibility sources.
"""Compatibility entry point; edit the indexed sources under tools/hok_rt56/checks/check_rt56_host_update/."""
from hok_rt56.compat import load_sections as _hok_load_sections

_hok_load_sections(globals(), (
    'checks/check_rt56_host_update/contracts.py',
    'checks/check_rt56_host_update/script_queries.py',
    'checks/check_rt56_host_update/host_inspector.py',
    'checks/check_rt56_host_update/inspection_entry.py',
    'checks/check_rt56_host_update/command_line.py',
))
del _hok_load_sections

if __name__ == "__main__":
    raise SystemExit(main())
