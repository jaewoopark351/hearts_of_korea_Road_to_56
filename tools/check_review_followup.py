#!/usr/bin/env python3
#20261203_kpopmodder: Keep the check_review_followup CLI/import contract while composing responsibility sources.
"""Compatibility entry point; edit the indexed sources under tools/hok_rt56/checks/check_review_followup/."""
from hok_rt56.compat import load_sections as _hok_load_sections

_hok_load_sections(globals(), (
    'checks/check_review_followup/contracts.py',
    'checks/check_review_followup/input_contracts.py',
    'checks/check_review_followup/script_queries.py',
    'checks/check_review_followup/effect_equivalence.py',
    'checks/check_review_followup/localisation_equivalence.py',
    'checks/check_review_followup/map_equivalence.py',
    'checks/check_review_followup/pair_validation.py',
    'checks/check_review_followup/historical_view.py',
    'checks/check_review_followup/current_geography.py',
    'checks/check_review_followup/check_composition.py',
    'checks/check_review_followup/command_line.py',
))
del _hok_load_sections

if __name__ == "__main__":
    raise SystemExit(main())
