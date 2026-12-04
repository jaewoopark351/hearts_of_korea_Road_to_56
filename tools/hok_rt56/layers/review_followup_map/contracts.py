#20261203_kpopmodder: Preserve review_followup_map contracts in the legacy public namespace.
"""Apply the reviewed one-row inland floating-harbor placement correction."""

from __future__ import annotations

from pathlib import PurePath


MAP_PATH = "map/buildings.txt"
RAW_OLD_ROW = b"1153;floating_harbor;4725.00;9.50;1289.00;-4.47;10065"
ROW_COUNT_DELTA = -1


#20261109_kpopmodder: Remove only the exact inherited harbor marker whose linked province is inland in the approved HOK map.
