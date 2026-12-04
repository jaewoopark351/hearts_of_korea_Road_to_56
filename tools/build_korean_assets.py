#!/usr/bin/env python3
#20261203_kpopmodder: Keep the build_korean_assets CLI/import contract while composing responsibility sources.
"""Compatibility entry point; edit the indexed sources under tools/hok_rt56/builders/build_korean_assets/."""
from hok_rt56.compat import load_sections as _hok_load_sections

_hok_load_sections(globals(), (
    'builders/build_korean_assets/contracts.py',
    'builders/build_korean_assets/text_editing.py',
    'builders/build_korean_assets/input_contracts.py',
    'builders/build_korean_assets/voice_registry.py',
    'builders/build_korean_assets/aircraft_models.py',
    'builders/build_korean_assets/payload_validation.py',
    'builders/build_korean_assets/output_composition.py',
    'builders/build_korean_assets/output_protection.py',
    'builders/build_korean_assets/output_io.py',
    'builders/build_korean_assets/command_line.py',
))
del _hok_load_sections

if __name__ == "__main__":
    raise SystemExit(main())
