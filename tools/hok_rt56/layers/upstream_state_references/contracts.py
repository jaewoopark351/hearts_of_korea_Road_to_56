#20261203_kpopmodder: Preserve upstream_state_references contracts in the legacy public namespace.
#!/usr/bin/env python3
"""Apply reviewed HOK reference fixes over the already integrated RT56 tree.

The caller supplies frozen donor inputs and owns output writes/provenance.
Foreign region IDs below are the reviewed RT56 geography, not donor IDs.
General Japanese/Chinese host repairs and the excluded MON challenge remain
with RT56.  This module does not read the live donor or write runtime files.
"""
from __future__ import annotations

import hashlib
import re
from pathlib import Path

from korean_state_split_shared import Node, parse, walk


#20261108_kpopmodder: Restore Korean route geography without replacing RT56 world data.
_DONOR_HASHES = {
    "common/decisions/KOR_decision.txt": "9A22D108DC50533BFF5E9DED621B4DB826A1D29709F9996CFC629A3E6E7EC9E4",
    "common/national_focus/korea.txt": "1E465973FC220C227F91DCEF7DAE1E30D99E811C462F00198CEA30CCF0CB5365",
    "common/national_focus/japan.txt": "1A9E1135F0123E752D206A82420F716227402DD49EB0E8BF369931FA57423DAE",
    "events/korea.txt": "ABE66AF64D6FB0BF15FB18FCBB7BCBAC50306EB6B60E79D77B486401CA398206",
    "history/countries/KCH - Korean China.txt": "D2C3846411A246DED91481DFE8931B64CC6D4CBB56219EA6EF363944118B1984",
    "common/scripted_effects/00_HOK_KOR_state_reference_effects.txt": "5210AC742976AADC47D2B75CACB8F5FE01D4E544F2244959F167A6E1C8757B74",
    "common/script_constants/zzzz_HOK_KOR_state_reference_constants.txt": "F0C0D7C645E2C8381B96C77FF986DF03908874E791E535851253E4F6F5B8F72F",
}
_HOST_INPUTS = {
    "common/scripted_effects/SOV_scripted_effects.txt": (
        "rt56", "B9D5AC00450D561069C15E664A78DBCFF38D7D43F2F441F3CCE5572586BC82CD"),
    "common/script_constants/state_groups.txt": (
        "vanilla", "7B920231ED30F856E4BF8503C50115BBD961176E72465DEB2859FAC6EC4757B9"),
}

JAPAN_ADDITIONS = (1105, 1106, 1107)
CHINA_CORE_ADDITIONS = tuple(range(1111, 1126))
# RT56 geography was checked against state provinces, names and undated
# ownership/cores.  High province IDs reused in Brazil/Ethiopia are excluded.
REGIONS = {
    "KOR_liberation_of_indochina": ((671, 670, 741, 286), (924, 925, 926, 927, 928)),
    "KOR_liberation_of_philippine": ((623, 327, 625, 624, 627, 626), (628, 1108, 1109, 1110)),
    "KOR_liberation_of_indonesia": ((672, 334, 335, 673, 667, 668, 669),
        (446, 738, 909, 974, 975, 976, 977, 978, 1126, 1127, 1128, 1135, 1137, 1142, 1143)),
    "KOR_liberation_of_maleisia": ((336, 333), (914, 915, 916, 951, 960, 1014, 1129, 1130, 1131)),
    "KOR_liberation_of_pamanyungan": ((522, 520, 519, 521, 285, 517, 518), (674, 870, 871, 872, 873)),
    "KOR_liberation_of_aotearoa": ((723, 284), (1136, 1139, 1140)),
}


