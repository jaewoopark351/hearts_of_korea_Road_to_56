#20261203_kpopmodder: Preserve check_korean_focus_update script parser in the legacy public namespace.
@dataclass(frozen=True)
class Entry:
    key: str
    op: str | None = None
    value: str | tuple["Entry", ...] | None = None


Block = tuple[Entry, ...]
LEXER = re.compile(r'\s+|\#[^\n]*|"(?:\\.|[^"\\])*"|[{}]|[<>=!]+|[^\s{}<>=!"#]+')
PREFIX = "HOK_KOR_"
FOCUS_PATH = "common/national_focus/korea.txt"
AI_PATH = "common/ai_strategy_plans/KOR_historical_strategy_plan.txt"
IDEA_PATHS = tuple(f"common/ideas/HOK_KOR_{part}_expansion.txt" for part in ("industry", "military", "democratic"))
DECISION_PATHS = tuple(f"common/decisions/HOK_KOR_{part}_expansion.txt" for part in ("industry", "democratic"))
EVENT_PATH = "events/HOK_KOR_democratic_expansion.txt"
# [2026-09-22]_kpopmodder: Audit the precise visual delta independently of the production builder.
ICON_MANIFEST = ROOT / "docs/data/HOK_KOREAN_FOCUS_ICON_MANIFEST.json"
ICON_GFX_PATHS = (
    "interface/HOK_KOR_focus_icons.gfx",
    "interface/HOK_KOR_focus_icons_shine.gfx",
    "interface/HOK_KOR_spirit_icons.gfx",
)
SHINE_OVERLAY = "gfx/interface/goals/shine_overlay.dds"
SHINE_EFFECT = "gfx/FX/buttonstate.lua"
# [2026-09-23]_kpopmodder: Only these seven legacy focuses adopt the reviewed second-wave layout fields.
LEGACY_LAYOUT_DELTA = {
    "KOR_support_gaema_plateau": {"relative_position_id", "x", "y"},
    "KOR_build_soyanggang_dam": {"relative_position_id", "x", "y"},
    "KOR_future_of_the_republic": {"offset", "x"},
    "KOR_long_live_the_dictatorship_of_the_proletariat": {"offset"},
    "KOR_democracy_advance_forward": {"offset", "x"},
    "KOR_empowering_the_nrsc": {"offset", "x"},
    "KOR_urihwangsilsaranghoe": {"offset", "x"},
}


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def parse(text: str) -> Block:
    tokens = []
    end = 0
    for match in LEXER.finditer(text):
        require(match.start() == end, f"unrecognized script token at {end}")
        token = match.group()
        end = match.end()
        if not token.isspace() and not token.startswith("#"):
            tokens.append(token[1:-1] if token.startswith('"') else token)
    require(end == len(text), "unrecognized trailing script token")
    index = 0

    def consume(nested: bool = False) -> Block:
        nonlocal index
        entries = []
        while index < len(tokens):
            key = tokens[index]
            index += 1
            if key == "}":
                require(nested, "unexpected closing brace")
                return tuple(entries)
            if index < len(tokens) and tokens[index] in ("=", ">", "<", ">=", "<=", "!=", "=="):
                op = tokens[index]
                index += 1
                require(index < len(tokens), f"missing value for {key}")
                value = tokens[index]
                index += 1
                if value == "{":
                    value = consume(True)
                entries.append(Entry(key, op, value))
            else:
                entries.append(Entry(key))
        require(not nested, "unclosed script block")
        return tuple(entries)

    return consume()


#20261107_kpopmodder: Recover only locked pre-split text for historical contracts; the new split gate checks actual output.
