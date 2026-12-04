#!/usr/bin/env python3
#20261203_kpopmodder: Keep the upstream_capture_news CLI/import contract while composing responsibility sources.
"""Compatibility entry point; edit the indexed sources under tools/hok_rt56/layers/upstream_capture_news/."""
from hok_rt56.compat import load_sections as _hok_load_sections

_hok_load_sections(globals(), (
    'layers/upstream_capture_news/contracts.py',
    'layers/upstream_capture_news/input_contracts.py',
    'layers/upstream_capture_news/script_queries.py',
    'layers/upstream_capture_news/news_transforms.py',
    'layers/upstream_capture_news/output_composition.py',
    'layers/upstream_capture_news/historical_view.py',
    'layers/upstream_capture_news/finalization.py',
    'layers/upstream_capture_news/output_protection.py',
    'layers/upstream_capture_news/ledger_rows.py',
    'layers/upstream_capture_news/command_line.py',
))
del _hok_load_sections

if __name__ == '__main__': raise SystemExit(main())
