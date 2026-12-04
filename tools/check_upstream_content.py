#!/usr/bin/env python3
#20261203_kpopmodder: Keep the check_upstream_content CLI/import contract while composing responsibility sources.
"""Compatibility entry point; edit the indexed sources under tools/hok_rt56/checks/check_upstream_content/."""
from hok_rt56.compat import load_sections as _hok_load_sections

_hok_load_sections(globals(), (
    'checks/check_upstream_content/contracts.py',
    'checks/check_upstream_content/script_parser.py',
    'checks/check_upstream_content/script_queries.py',
    'checks/check_upstream_content/expected_expansion.py',
    'checks/check_upstream_content/localisation_queries.py',
    'checks/check_upstream_content/content_inspector.py',
    'checks/check_upstream_content/inspection_entry.py',
    'checks/check_upstream_content/command_line.py',
))
del _hok_load_sections

if __name__ == "__main__":
    raise SystemExit(main())
