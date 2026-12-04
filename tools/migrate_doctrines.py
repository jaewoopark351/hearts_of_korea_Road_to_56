#!/usr/bin/env python3
#20261203_kpopmodder: Keep the migrate_doctrines CLI/import contract while composing responsibility sources.
"""Compatibility entry point; edit the indexed sources under tools/hok_rt56/maintenance/migrate_doctrines/."""
from hok_rt56.compat import load_sections as _hok_load_sections

_hok_load_sections(globals(), (
    'maintenance/migrate_doctrines/contracts.py',
    'maintenance/migrate_doctrines/input_contracts.py',
    'maintenance/migrate_doctrines/script_editing.py',
    'maintenance/migrate_doctrines/technology_validation.py',
    'maintenance/migrate_doctrines/reference_contracts.py',
    'maintenance/migrate_doctrines/korean_history.py',
    'maintenance/migrate_doctrines/foreign_history.py',
    'maintenance/migrate_doctrines/output_composition.py',
    'maintenance/migrate_doctrines/output_io.py',
    'maintenance/migrate_doctrines/command_line.py',
))
del _hok_load_sections

if __name__ == "__main__":
    raise SystemExit(main())
