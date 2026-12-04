#!/usr/bin/env python3
#20261203_kpopmodder: Keep the korean_equipment_localisation CLI/import contract while composing responsibility sources.
"""Compatibility entry point; edit the indexed sources under tools/hok_rt56/layers/korean_equipment_localisation/."""
from hok_rt56.compat import load_sections as _hok_load_sections

_hok_load_sections(globals(), (
    'layers/korean_equipment_localisation/contracts.py',
    'layers/korean_equipment_localisation/path_contracts.py',
    'layers/korean_equipment_localisation/localisation_queries.py',
    'layers/korean_equipment_localisation/input_contracts.py',
    'layers/korean_equipment_localisation/korean_projection.py',
    'layers/korean_equipment_localisation/descriptor_contract.py',
    'layers/korean_equipment_localisation/host_contract.py',
    'layers/korean_equipment_localisation/output_composition.py',
    'layers/korean_equipment_localisation/output_protection.py',
    'layers/korean_equipment_localisation/ledger_rows.py',
    'layers/korean_equipment_localisation/command_line.py',
))
del _hok_load_sections

if __name__ == '__main__':
    raise SystemExit(main())
