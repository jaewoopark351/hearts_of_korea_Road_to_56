#20261203_kpopmodder: Preserve build_integration_manifest classification contracts in the legacy public namespace.
@dataclass(frozen=True)
class Rule:
    integration_class: str
    outputs: tuple[str, ...] = ()
    reason: str = ""


def same_path(integration_class: str, reason: str) -> Rule:
    return Rule(integration_class, ("{same}",), reason)


EXPLICIT: dict[str, Rule] = {
    # Project/release metadata is authored for the successor, not inherited.
    "AGENTS.md": same_path("OVERRIDE", "신규 포트의 작업·안전·검증 계약"),
    "README.md": same_path("OVERRIDE", "신규 포트의 사용자 안내와 현재 상태"),
    "descriptor.mod": same_path("OVERRIDE", "RT56 전용 의존성과 신규 업로드 정체성"),

    # RT56/global systems that must not be shadowed by stale donor copies.
    "common/difficulty_settings/00_difficulty.txt": Rule(
        "USE_RT56", reason="현재 RT56 난이도 정의가 공용 시스템을 소유"
    ),
    "common/on_actions/04_mtg_on_actions.txt": Rule(
        "USE_RT56", reason="현재 RT56 MTG on_action을 그대로 사용"
    ),
    "gfx/loadingscreens/load_10.dds": Rule(
        "USE_RT56", reason="공유 RT56 로딩 화면을 중복 선적하지 않음"
    ),
    "gfx/loadingscreens/load_11.dds": Rule(
        "USE_RT56", reason="공유 RT56 로딩 화면을 중복 선적하지 않음"
    ),
    "gfx/models/units/planes/KOR_plane_heavy_diffuse.dds": same_path(
        "ASSET_COPY", "HOK 한국 대형기 mesh와 짝을 이루는 원본 diffuse payload"
    ),
    "gfx/models/units/planes/KOR_plane_light_diffuse.dds": same_path(
        "ASSET_COPY", "HOK 한국 경량기 mesh와 짝을 이루는 원본 diffuse payload"
    ),
    "gfx/models/units/planes/KOR_plane_medium_diffuse.dds": same_path(
        "ASSET_COPY", "HOK 한국 중형기 mesh와 짝을 이루는 원본 diffuse payload"
    ),
    "sound/voice_korea.asset": Rule(
        "THREE_WAY_MERGE",
        ("sound/r56_vo_Korean.asset",),
        "RT56 category/compressor에 HOK 음원·재생 목록·volume을 병합한 단일 registry",
    ),

    # Optional non-Korean challenge modules are deliberately outside scope.
    "common/ai_strategy/FIN_finppong.txt": Rule(
        "USE_RT56", reason="한국 전용 포트에서 FIN 도전 모듈 제외"
    ),
    "common/characters/MON_mongppong.txt": Rule(
        "USE_RT56", reason="한국 전용 포트에서 MON 도전 모듈 제외"
    ),
    "common/on_actions/finnppong_on_actions.txt": Rule(
        "USE_RT56", reason="한국 전용 포트에서 FIN 도전 모듈 제외"
    ),
    "common/on_actions/mongppong_on_actions.txt": Rule(
        "USE_RT56", reason="한국 전용 포트에서 MON 도전 모듈 제외"
    ),
    "common/on_actions/sibbppong_on_actions.txt": Rule(
        "USE_RT56", reason="한국 전용 포트에서 SIB 도전 모듈 제외"
    ),
    "common/units/names_divisions/MON_names_divisions.txt": Rule(
        "USE_RT56", reason="RT56 몽골 편제명 정의를 유지"
    ),
    "history/countries/MON - Mongolia.txt": Rule(
        "USE_RT56", reason="RT56 몽골 국가사를 유지"
    ),
    "gfx/interface/decisions/decision_cat_generic_greater_mongolia.dds": Rule(
        "USE_RT56", reason="제외된 MON 도전 모듈의 미사용 자산"
    ),
    "gfx/interface/decisions/decision_cat_generic_unite_mongolia.dds": Rule(
        "USE_RT56", reason="제외된 MON 도전 모듈의 미사용 자산"
    ),
    "gfx/event_pictures/newsj_event_001.dds": Rule(
        "USE_RT56", reason="호출되지 않는 일본 전용 뉴스 이벤트와 함께 제외"
    ),
    "gfx/event_pictures/newsj_event_002.dds": Rule(
        "USE_RT56", reason="호출되지 않는 일본 전용 뉴스 이벤트와 함께 제외"
    ),
    "gfx/event_pictures/newsj_event_003.dds": Rule(
        "USE_RT56", reason="호출되지 않는 일본 전용 뉴스 이벤트와 함께 제외"
    ),
    "gfx/event_pictures/newsj_event_004.dds": Rule(
        "USE_RT56", reason="호출되지 않는 일본 전용 뉴스 이벤트와 함께 제외"
    ),
    "gfx/event_pictures/newsk_event_022.dds": Rule(
        "USE_RT56", reason="제외된 FIN 도전 이벤트 newsk.27의 고아 그림 자산"
    ),

    # Shared text databases are regenerated from the current host and reviewed HOK delta.
    "common/bookmarks/the_gathering_storm.txt": same_path(
        "THREE_WAY_MERGE", "RT56 bookmark base에 HOK 한국 시작 블록만 병합"
    ),
    # [2026-09-22]_kpopmodder: MAN has no donor row; attribute this RT56-host-only merge to its KOR integration cause.
    "common/characters/KOR.txt": Rule(
        "THREE_WAY_MERGE",
        (
            "common/characters/KOR.txt",
            "common/characters/zz_hok_rt56_kor_host_references.txt",
            "common/characters/MAN.txt",
        ),
        #20261101_kpopmodder: Attribute the selected advisor trait update without replacing the merged character database or host glue.
        "HOK 한국 인물·미모집 정책 유지; RT56 김창룡 정의 원본 복원 및 donor에 없는 RT56 MAN의 KOR 고문 고용 검사 두 곳만 조건부 character trigger로 병합; "
        "2026-11-01 KOR_Ilhan_Yu: KOR_economist -> financial_expert; donor f79cebf working-tree common/characters/KOR.txt SHA256 EC8EEEC8BA2A3055BE8F01466353A0575330C87660CE90E0663A461838D8C2D8; docs/implementation/2026-11-01-ilhan-yu-financial-expert-port.md",
    ),
    "common/countries/colors.txt": Rule(
        "THREE_WAY_MERGE",
        ("common/countries/zz_hok_rt56_colors.txt",),
        "공용 전체 파일 대신 HOK 고유 색상만 추가 파일로 분리",
    ),
    "common/countries/cosmetic.txt": Rule(
        "THREE_WAY_MERGE",
        ("common/countries/zz_hok_rt56_cosmetic.txt",),
        "공용 전체 파일 대신 HOK 고유 cosmetic 정의만 분리",
    ),
    "common/decisions/JAP.txt": same_path(
        "THREE_WAY_MERGE", "현재 일본 결정에 필요한 한국 독립 delta를 리베이스"
    ),
    "common/decisions/KOR.txt": same_path(
        "THREE_WAY_MERGE", "현재 바닐라 한국 결정에 새 한국 state 집합만 병합"
    ),
    "common/intelligence_agencies/00_intelligence_agencies.txt": Rule(
        "THREE_WAY_MERGE",
        ("common/intelligence_agencies/zz_hok_rt56_intelligence_agencies.txt",),
        "공용 전체 파일 대신 HOK 한국 기관만 추가",
    ),
    "common/military_industrial_organization/organizations/00_generic_organization.txt": same_path(
        "THREE_WAY_MERGE", "RT56 generic MIO base에 HOK 한국 제외 조건만 병합"
    ),
    "common/military_industrial_organization/organizations/KOR_organization.txt": same_path(
        "THREE_WAY_MERGE", "RT56 소유권·가용 조건과 HOK 항공 MIO 설계를 병합"
    ),
    "common/names/00_names.txt": Rule(
        "THREE_WAY_MERGE",
        ("common/names/zz_hok_rt56_names.txt",),
        "공용 전체 파일 대신 HOK 고유 이름 목록만 추가",
    ),
    "common/national_focus/china_shared_TSR.txt": same_path(
        "THREE_WAY_MERGE", "현재 RT56 중국 공유 중점에 HOK 한국 delta를 병합"
    ),
    "common/on_actions/14_sea_on_actions.txt": same_path(
        "THREE_WAY_MERGE", "현재 RT56 SEA on_action에 한국 독립 연결만 병합"
    ),
    "common/peace_conference/ai_peace/SOV.txt": same_path(
        "THREE_WAY_MERGE", "현재 바닐라 평화 AI에 전체 한국 state 집합만 병합"
    ),
    "common/peace_conference/ai_peace/USA.txt": same_path(
        "THREE_WAY_MERGE", "현재 바닐라 평화 AI에 전체 한국 state 집합만 병합"
    ),
    "common/scripted_effects/SP_scripted_effects.txt": same_path(
        "THREE_WAY_MERGE", "현재 바닐라 특수 프로젝트 effect에 HOK 한국 분기만 병합"
    ),
    "common/scripted_triggers/JAP_scripted_triggers.txt": same_path(
        "THREE_WAY_MERGE", "현재 바닐라 일본 trigger에 독립 한국 state 집합만 병합"
    ),
    "common/scripted_triggers/unit_medals_scripted_triggers.txt": same_path(
        "THREE_WAY_MERGE", "현재 훈장 trigger 집합에 HOK 한국 trigger만 병합"
    ),
    "common/units/names_divisions/KOR_names_divisions.txt": same_path(
        "THREE_WAY_MERGE", "HOK 편제명과 RT56 KOR_MOT_01을 병합"
    ),
    "common/units/names_ships/KOR_ship_names.txt": same_path(
        "THREE_WAY_MERGE", "HOK 함명과 RT56 함종 그룹을 병합"
    ),
    "events/ElectionEvents.txt": same_path(
        "THREE_WAY_MERGE", "현재 선거 이벤트에 HOK 한국 분기만 병합"
    ),
    "events/SEA_Japan.txt": same_path(
        "THREE_WAY_MERGE", "현재 SEA 일본 이벤트에 한국 독립 delta를 병합"
    ),
    "events/WTT_Japan.txt": same_path(
        "THREE_WAY_MERGE", "현재 WTT 일본 이벤트에 한국 독립 delta를 병합"
    ),
    "history/countries/JAP - Japan.txt": same_path(
        "THREE_WAY_MERGE", "현재 일본 국가사에 독립 한국을 위한 최소 delta 적용"
    ),
    "history/general/generic_advisors.txt": same_path(
        "THREE_WAY_MERGE", "현재 generic advisor base에 필요한 한국 제외 조건만 병합"
    ),
    "history/units/JAP_1936_naval.txt": Rule(
        "USE_RT56", reason="낡은 donor OOB를 싣지 않고 현재 RT56 항목을 유지"
    ),
    "history/units/JAP_1936.txt": same_path(
        "THREE_WAY_MERGE", "현재 바닐라 OOB에 독립 한국을 위한 주둔 재배치만 병합"
    ),
    "history/units/JAP_1936_nsb.txt": same_path(
        "THREE_WAY_MERGE", "현재 바닐라 NSB OOB에 한국 주둔 재배치만 병합"
    ),
    "history/units/JAP_1936_naval_legacy.txt": same_path(
        "THREE_WAY_MERGE",
        "현재 바닐라 legacy naval OOB에 쓰시마 배치만 병합",
    ),

    # Logical asset collisions are pruned even though the physical paths differ.
    "gfx/entities/_HoK_units_planes.asset": same_path(
        "THREE_WAY_MERGE",
        "충돌하는 HOK 기본 항공 entity를 hok_rt56_ ID로 이전하고 RT56 supply state 병합",
    ),
    "gfx/entities/kor_planes.gfx": same_path(
        "THREE_WAY_MERGE", "충돌하는 HOK 기본 항공 mesh를 hok_rt56_ 고유 ID로 복원"
    ),
    "gfx/interface/equipmentdesigner/graphic_db/00_hok_plane_icons.txt": same_path(
        "THREE_WAY_MERGE", "삭제된 장비 참조와 HOK 고유 항공 entity 소비 경로를 이전"
    ),

    # Explicit Korea ownership where the host definition is intentionally replaced.
    "common/ideas/korea.txt": same_path(
        "OVERRIDE", "HOK 한국 아이디어 설계가 이 포트의 의도적 소유 영역"
    ),
    "common/national_focus/korea.txt": same_path(
        # [2026-09-22]_kpopmodder: Record the isolated donor follow-up without changing the pinned tree provenance.
        "OVERRIDE", "HOK 한국 중점 트리를 ID 마이그레이션 후 제공; donor 698b6eb의 독립당 부분 동원 보상만 후속 반영 (docs/implementation/2026-09-22-independent-party-reward.md)"
    ),
    "history/countries/KOR - Korea.txt": same_path(
        "OVERRIDE", "독립 HOK 한국의 1936 시작 국가사를 의도적으로 제공"
    ),
    "interface/frontendmainviewbg.gfx": same_path(
        "OVERRIDE", "신규 포트의 HOK 브랜딩 배경을 의도적으로 사용"
    ),

    # The global Korean map is synthesized from RT56 plus the pixel/reference delta.
    #20261001_kpopmodder: Record the audited HOK airbase-site selection within the existing map merge.
    #20261011_kpopmodder: Record the exact HOK-first rocket placement repair separately from the existing airbase merge.
    "map/buildings.txt": same_path("BINARY_MERGE", "RT56 전역 buildings에 이식된 한국 참조 합성; 평안·충청의 중복 RT56 공군기지 좌표 2개를 HOK 좌표로 대체 (docs/implementation/2026-10-01-korean-airbase-site-fix.md); 함경918 HOK 미사일 위치1행 복원 및 함경·충청1145 RT56 위치3행 제외, 나머지 배치 보존 (docs/implementation/2026-10-11-korean-rocket-site-fix.md)"),
    "map/definition.csv": same_path("BINARY_MERGE", "RT56 definition base에 새 province 34개 합성"),
    "map/provinces.bmp": same_path("BINARY_MERGE", "RT56 bitmap base에 HOK 한국 픽셀 delta 합성"),
    "map/railways.txt": same_path("BINARY_MERGE", "RT56 전역 railway에 이식된 한국 연결 합성"),
    "map/strategicregions/186-Korea.txt": same_path(
        "BINARY_MERGE", "RT56 전략 지역에 이식된 한국 province membership 합성"
    ),
    "map/supply_nodes.txt": same_path("BINARY_MERGE", "RT56 전역 supply node에 한국 참조 합성"),
    "map/unitstacks.txt": same_path("BINARY_MERGE", "RT56 전역 unit stack에 한국 위치 합성"),
    "history/states/525-South Korea.txt": same_path(
        "BINARY_MERGE", "RT56 state 525를 한국 지형 delta에 맞춰 재구축"
    ),
    "history/states/527-North Korea.txt": same_path(
        "BINARY_MERGE", "RT56 state 527을 한국 지형 delta에 맞춰 재구축"
    ),
    "history/states/528-Nagasaki.txt": same_path(
        "BINARY_MERGE", "RT56 state 528을 쓰시마 분리에 맞춰 재구축"
    ),
    "history/states/1028 - Hamgyong.txt": Rule(
        "BINARY_MERGE", ("history/states/918-Hamgyong.txt",), "충돌 state 1028을 918로 이전"
    ),
    "history/states/1029 - Gangwon.txt": Rule(
        "BINARY_MERGE", ("history/states/1144-Gangwon.txt",), "충돌 state 1029를 1144로 이전"
    ),
    "history/states/1030 - Gyeongsang.txt": Rule(
        "BINARY_MERGE", ("history/states/920-Gyeongsang.txt",), "충돌 state 1030을 920으로 이전"
    ),
    "history/states/1031 - Chungcheong Jeolla.txt": Rule(
        "BINARY_MERGE", ("history/states/1145-Chungcheong.txt",), "복합 donor state에서 충청 state 1145 재구축"
    ),
    "history/states/1082 - Jeolla.txt": Rule(
        "BINARY_MERGE", ("history/states/919-Jeolla.txt",), "충돌 state 1082를 919로 이전"
    ),
    "history/states/1083 - Hwanghae.txt": Rule(
        "BINARY_MERGE", ("history/states/917-Hwanghae.txt",), "충돌 state 1083을 917로 이전"
    ),
    "history/states/1084 - Jeju.txt": Rule(
        "BINARY_MERGE", ("history/states/1146-Jeju.txt",), "충돌 state 1084를 1146으로 이전"
    ),
    "history/states/1085 - Tsushima.txt": Rule(
        "BINARY_MERGE", ("history/states/1147-Tsushima.txt",), "충돌 state 1085를 1147로 이전"
    ),
}


# RT56 ships these exact HOK/RT56 paths.  HOK art is kept deliberately, but
# classified as provenance-bearing assets instead of pretending it is a text override.
HOK_ASSET_OVERRIDES = {
    "gfx/flags/KOR_communism.tga",
    "gfx/flags/KOR_democratic.tga",
    "gfx/flags/KOR_fascism.tga",
    "gfx/flags/KOR_neutrality.tga",
    "gfx/flags/medium/KOR_communism.tga",
    "gfx/flags/medium/KOR_fascism.tga",
    "gfx/flags/medium/KOR_neutrality.tga",
    "gfx/flags/small/KOR_communism.tga",
    "gfx/flags/small/KOR_fascism.tga",
    "gfx/flags/small/KOR_neutrality.tga",
}
for _path in HOK_ASSET_OVERRIDES:
    EXPLICIT[_path] = same_path(
        "ASSET_COPY", "HOK 고유 한국 시각 정체성 자산; 출처를 유지해 의도적으로 선적"
    )
EXPLICIT["thumbnail.png"] = same_path(
    "OVERRIDE", "별도 호환판 Workshop 항목을 위해 제작한 호환판 전용 썸네일"
)
EXPLICIT["thumbnail_full.png"] = same_path(
    "OVERRIDE", "별도 호환판 식별을 위해 제작한 호환판 전용 원본 크기 썸네일"
)

for _index in range(1, 6):
    EXPLICIT[f"sound/kor/kor_Idle_{_index:03d}.wav"] = same_path(
        "ASSET_COPY", "HOK 한국 음성 payload; 논리 ID는 병합 registry가 단독 등록"
    )
for _kind, _count in (("Neutral", 4), ("Positive", 5), ("Retreat", 4)):
    for _index in range(1, _count + 1):
        EXPLICIT[f"sound/kor/kor_{_kind}_{_index:03d}.wav"] = same_path(
            "ASSET_COPY", "HOK 한국 음성 payload; 논리 ID는 병합 registry가 단독 등록"
        )

for _size in ("", "medium/", "small/"):
    for _tag in ("JAP_yamato_kyowakoku", "JAP_daiwa_mingoku", "JAP_fuso_gasshukoku"):
        EXPLICIT[f"gfx/flags/{_size}{_tag}.tga"] = Rule(
            "USE_RT56", reason="runtime 참조가 없는 비한국 일본 cosmetic flag를 제외"
        )

for _focus in (
    "proclaim_the_republic",
    "oppose_peace_preservation_law",
    "integrate_nanyo_gunto",
    "joint_staff_office",
    "demand_sagaren",
    "free_election_in_taiwan",
    "memories_of_taisho_democracy",
    "purge_the_militarists",
    "rok_jpn_free_trade_agreement",
    "develop_home_island",
):
    EXPLICIT[f"gfx/interface/goals/focus_JAP_{_focus}.dds"] = Rule(
        "USE_RT56", reason="runtime 참조가 없는 비한국 일본 focus 자산을 제외"
    )

for _path in (
    "gfx/interface/ideas/idea_jap_joint_staff_office.dds",
    "gfx/interface/ideas/idea_jap_tachikawa.dds",
    "gfx/event_pictures/report_event_jap_fuse_tatsuji.dds",
    "gfx/event_pictures/report_event_japanese_people_protest.dds",
    "gfx/leaders/JAP/portrait_Japan_jnlc.dds",
    "gfx/leaders/JAP/Portrait_Japan_Tatsuji_Fuse.dds",
    "gfx/leaders/JAP/Portrait_Japan_Tadamichi_kuribayashi.dds",
    "gfx/interface/ideas/idea_Japan_Tadamichi_kuribayashi.dds",
    "gfx/leaders/JAP/Portrait_Japan_Sigesaburo_miyazaki.dds",
    "gfx/interface/ideas/idea_Japan_Sigesaburo_miyazaki.dds",
    "gfx/leaders/JAP/Portrait_Japan_Shin_Yoshida.dds",
    "gfx/interface/ideas/idea_Japan_Shin_Yoshida.dds",
    "gfx/leaders/JAP/Portrait_Japan_Mitsumasa_Yonai.dds",
    "gfx/interface/ideas/idea_Japan_Mitsumasa_Yonai.dds",
    "gfx/leaders/JAP/Portrait_Japan_Masatomi_Kimura.dds",
    "gfx/interface/ideas/idea_Japan_Masatomi_Kimura.dds",
    "gfx/leaders/JAP/Portrait_Japan_Renya_Mutaguchi.dds",
    "gfx/interface/ideas/idea_Japan_Renya_Mutaguchi.dds",
    "gfx/leaders/JAP/Portrait_Japan_Tamon_Yamaguchi.dds",
    "gfx/interface/ideas/idea_Japan_Tamon_Yamaguchi.dds",
    "gfx/interface/decisions/decision_cat_jap_unite_karafuto.dds",
    "gfx/event_pictures/report_event_jap_rok_jpn_talks.dds",
    "gfx/interface/goals/focus_kor_japanese_trade.dds",
    "gfx/flags/RAJ_bharat_democratic.tga",
):
    EXPLICIT[_path] = Rule(
        "USE_RT56", reason="runtime 참조가 없는 비한국 donor 자산을 제외"
    )

EXPLICIT["music/Minshu_ikki.ogg"] = Rule(
    "USE_RT56",
    reason=(
        "삭제된 HOK JAP 민주화 경로의 song 조건만 있었고 KOR focus에는 재생 "
        "연결이 없는 고아 OGG; 최종 소유권 확인 전 기존 범위 밖 판정 유지"
    ),
)


# [2026-09-22]_kpopmodder: Classify the seventeen approved Korean additions explicitly; preserve all prior ownership decisions.
KOREAN_UPDATE_ADDITIONS = {
    "common/decisions/HOK_KOR_democratic_expansion.txt": "한국 민주 원조·협정·공동개발 결정",
    "common/decisions/HOK_KOR_industry_expansion.txt": "이전된 한국 주 ID를 사용하는 지역 산업 결정",
    "common/decisions/categories/HOK_KOR_democratic_expansion.txt": "한국 민주 결정 분류",
    "common/decisions/categories/HOK_KOR_industry_expansion.txt": "한국 지역 산업 결정 분류",
    "common/ideas/HOK_KOR_democratic_expansion.txt": "한국 민주 내정·원조·외교 협정 국민정신",
    "common/ideas/HOK_KOR_industry_expansion.txt": "한국 산업·교육·생산 방식 국민정신",
    "common/ideas/HOK_KOR_military_expansion.txt": "한국 육해공군 확장 국민정신",
    "common/modifiers/HOK_KOR_democratic_expansion.txt": "한국과 수락국의 쌍방 면허생산 관계 보정",
    "events/HOK_KOR_democratic_expansion.txt": "한국 협정 수락·거절·통보 이벤트",
    "localisation/english/HOK_KOR_democratic_expansion_l_english.yml": "한국 민주·외교 확장 현지화의 english 채널",
    "localisation/english/HOK_KOR_expansion_navigation_l_english.yml": "한국 중점 바로가기 현지화의 english 채널",
    "localisation/english/HOK_KOR_industry_expansion_l_english.yml": "한국 산업 확장 현지화의 english 채널",
    "localisation/english/HOK_KOR_military_expansion_l_english.yml": "한국 군사 확장 현지화의 english 채널",
    "localisation/korean/HOK_KOR_democratic_expansion_l_korean.yml": "한국 민주·외교 확장 현지화의 korean 채널",
    "localisation/korean/HOK_KOR_expansion_navigation_l_korean.yml": "한국 중점 바로가기 현지화의 korean 채널",
    "localisation/korean/HOK_KOR_industry_expansion_l_korean.yml": "한국 산업 확장 현지화의 korean 채널",
    "localisation/korean/HOK_KOR_military_expansion_l_korean.yml": "한국 군사 확장 현지화의 korean 채널",
}
for _path, _reason in KOREAN_UPDATE_ADDITIONS.items():
    EXPLICIT[_path] = same_path("ADD", f"HOK 한국 후속 업데이트: {_reason}")


