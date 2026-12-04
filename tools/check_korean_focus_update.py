#!/usr/bin/env python3
#20261203_kpopmodder: Keep the check_korean_focus_update CLI/import contract while composing responsibility sources.
"""Compatibility entry point; edit the indexed sources under tools/hok_rt56/checks/check_korean_focus_update/."""
from hok_rt56.compat import load_sections as _hok_load_sections

_hok_load_sections(globals(), (
    'checks/check_korean_focus_update/contracts.py',
    'checks/check_korean_focus_update/script_parser.py',
    'checks/check_korean_focus_update/payload_views.py',
    'checks/check_korean_focus_update/script_queries.py',
    'checks/check_korean_focus_update/focus_contract.py',
    'checks/check_korean_focus_update/condition_evaluation.py',
    'checks/check_korean_focus_update/ai_contract.py',
    'checks/check_korean_focus_update/regional_projects.py',
    'checks/check_korean_focus_update/school_project.py',
    'checks/check_korean_focus_update/allied_projects.py',
    'checks/check_korean_focus_update/logical_id_collisions.py',
    'checks/check_korean_focus_update/source_equivalence.py',
    'checks/check_korean_focus_update/icon_assets.py',
    'checks/check_korean_focus_update/reference_closure.py',
    'checks/check_korean_focus_update/ideas.py',
    'checks/check_korean_focus_update/consent_events.py',
    'checks/check_korean_focus_update/mutation_self_checks.py',
    'checks/check_korean_focus_update/check_composition.py',
    'checks/check_korean_focus_update/command_line.py',
))
del _hok_load_sections

if __name__ == "__main__":
    raise SystemExit(main())
