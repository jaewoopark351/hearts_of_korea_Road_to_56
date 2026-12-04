#!/usr/bin/env python3
#20261203_kpopmodder: Keep the migrate_hok_ids CLI/import contract while composing responsibility sources.
"""Compatibility entry point; edit the indexed sources under tools/hok_rt56/maintenance/migrate_hok_ids/."""
from hok_rt56.compat import load_sections as _hok_load_sections

_hok_load_sections(globals(), (
    'maintenance/migrate_hok_ids/contracts.py',
    'maintenance/migrate_hok_ids/numeric_migration.py',
    'maintenance/migrate_hok_ids/targeted_repairs.py',
    'maintenance/migrate_hok_ids/localisation_repairs.py',
    'maintenance/migrate_hok_ids/script_editing.py',
    'maintenance/migrate_hok_ids/regional_reference_repairs.py',
    'maintenance/migrate_hok_ids/event_repairs.py',
    'maintenance/migrate_hok_ids/historical_contract.py',
    'maintenance/migrate_hok_ids/migration_composition.py',
    'maintenance/migrate_hok_ids/command_line.py',
))
del _hok_load_sections

if __name__ == "__main__":
    raise SystemExit(main())
