#20261203_kpopmodder: Preserve prune_rt56_owned_files contracts in the legacy public namespace.
#!/usr/bin/env python3
"""Remove donor files whose runtime ownership is explicitly assigned to RT56."""

from __future__ import annotations

import argparse
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

RT56_OWNED = [
    "common/difficulty_settings/00_difficulty.txt",
    "common/on_actions/04_mtg_on_actions.txt",
    "history/units/JAP_1936_naval.txt",
    "gfx/loadingscreens/load_10.dds",
    "gfx/loadingscreens/load_11.dds",
    # The donor registry would duplicate KOR sound/soundeffect IDs.  The HOK
    # WAV payloads are retained and consumed by the generated single-owner
    # sound/r56_vo_Korean.asset instead.
    "sound/voice_korea.asset",
]


