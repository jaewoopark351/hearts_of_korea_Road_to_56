#!/usr/bin/env python3
#20261203_kpopmodder: Keep the check_korean_second_wave CLI/import contract while composing responsibility sources.
"""Compatibility entry point; edit the indexed sources under tools/hok_rt56/checks/check_korean_second_wave/."""
from hok_rt56.compat import load_sections as _hok_load_sections

_hok_load_sections(globals(), (
    'checks/check_korean_second_wave/contracts.py',
    'checks/check_korean_second_wave/historical_shipbuilding.py',
    'checks/check_korean_second_wave/prerequisite_projection.py',
    'checks/check_korean_second_wave/royal_projection.py',
    'checks/check_korean_second_wave/expected_sources.py',
    'checks/check_korean_second_wave/prerequisite_contract.py',
    'checks/check_korean_second_wave/royal_layout.py',
    'checks/check_korean_second_wave/royal_contract.py',
    'checks/check_korean_second_wave/document_inventory.py',
    'checks/check_korean_second_wave/second_wave_inventory.py',
    'checks/check_korean_second_wave/second_wave_layout.py',
    'checks/check_korean_second_wave/second_wave_projects.py',
    'checks/check_korean_second_wave/asset_contract.py',
    'checks/check_korean_second_wave/localisation_contract.py',
    'checks/check_korean_second_wave/historical_map.py',
    'checks/check_korean_second_wave/material_cycle.py',
    'checks/check_korean_second_wave/prose_contract.py',
    'checks/check_korean_second_wave/reference_closure.py',
    'checks/check_korean_second_wave/civic_sources.py',
    'checks/check_korean_second_wave/civic_semantics.py',
    'checks/check_korean_second_wave/civic_presentation.py',
    'checks/check_korean_second_wave/civic_check_composition.py',
    'checks/check_korean_second_wave/civic_mutation_checks.py',
    'checks/check_korean_second_wave/second_wave_check_composition.py',
    'checks/check_korean_second_wave/prerequisite_mutation_checks.py',
    'checks/check_korean_second_wave/royal_mutation_checks.py',
    'checks/check_korean_second_wave/second_wave_mutation_checks.py',
    'checks/check_korean_second_wave/shipbuilding_sources.py',
    'checks/check_korean_second_wave/shipbuilding_semantics.py',
    'checks/check_korean_second_wave/shipbuilding_presentation.py',
    'checks/check_korean_second_wave/shipbuilding_references.py',
    'checks/check_korean_second_wave/shipbuilding_check_composition.py',
    'checks/check_korean_second_wave/shipbuilding_mutation_checks.py',
    'checks/check_korean_second_wave/feature_contracts.py',
    'checks/check_korean_second_wave/democratic_layout.py',
    'checks/check_korean_second_wave/command_line.py',
))
del _hok_load_sections

if __name__ == "__main__":
    raise SystemExit(main())
