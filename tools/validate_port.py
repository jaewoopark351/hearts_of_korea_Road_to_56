#!/usr/bin/env python3
#20261203_kpopmodder: Keep the validate_port CLI/import contract while composing responsibility sources.
"""Compatibility entry point; edit the indexed sources under tools/hok_rt56/checks/validate_port/."""
from hok_rt56.compat import load_sections as _hok_load_sections

_hok_load_sections(globals(), (
    'checks/validate_port/contracts.py',
    'checks/validate_port/reporting.py',
    'checks/validate_port/runtime_inventory.py',
    'checks/validate_port/generator_contracts.py',
    'checks/validate_port/script_structure.py',
    'checks/validate_port/descriptor_contract.py',
    'checks/validate_port/retired_tokens.py',
    'checks/validate_port/localisation_contracts.py',
    'checks/validate_port/script_queries.py',
    'checks/validate_port/geographic_coverage.py',
    'checks/validate_port/logical_id_queries.py',
    'checks/validate_port/logical_id_collisions.py',
    'checks/validate_port/character_contract.py',
    'checks/validate_port/required_content.py',
    'checks/validate_port/command_line.py',
    'checks/validate_port/runtime_source_contract.py',
))
del _hok_load_sections

if __name__ == "__main__":
    raise SystemExit(main())
