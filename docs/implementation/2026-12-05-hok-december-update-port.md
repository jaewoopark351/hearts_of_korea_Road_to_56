# 2026-12-05 원본 병기창·시작 잠수함 업데이트 이식

상태: **구현 반영 / RT56 게임 검증 대기**. 이 계층의 동작·생성 담당·현지화·지리·출처를 수정하거나 검증하기 전에 이 기록과 [편집 안내](../HOK_RUNTIME_SOURCE_LAYOUT.md), [변경 영향 절차](../HOK_CHANGE_COVERAGE_REVIEW.md)를 읽는다. 원본의 실행 성공은 호환판의 실행 증거가 아니다.

## 범위와 기준

사용자의 `C:\hoi\hearts_of_korea` 최신 업데이트 반영 요청을 구현 승인으로 적용했다. 원본의 민주주의 병기창과 시작 잠수함 변경을 선택 이식한다. RT56 세계 지도·공유 장비 정의·기존 한국 중점의 선행/배치/AI는 보존한다. 원본은 읽기 전용이며 커밋·푸시·배포·외부 설정 변경은 수행하지 않는다.

| 기준 | 이번 관측 |
|---|---|
| 호환판 | `feat/korean-focus-update-20260922@8e66b264fbbe39c4df1d6e7a473dce442db19cc0`; 작업 시작 시 tracked/untracked 변경 없음 |
| HOK 원본 | `9346b3588ff1b08e1a57b1d392ce078ad6110933` 위 미커밋·미추적 업데이트 포함. HEAD만으로 새 콘텐츠를 식별하지 않음 |
| 게임 설치 | `Operation Postern v1.20.1.0.0fd1 (724a)`, `launcher-settings.json` 읽기 관측. 이번 실행 checksum이 아님 |
| RT56 | Workshop `820260968`, manifest `5733458096425594575`; descriptor `supported_version=1.20.*` |
| 호환판 descriptor | 기존 `1.19.*`, RT56·Korean Language·RT56 Korean Translation, 호환 item `3796816200`; 이번 변경 대상 아님 |
| launcher | 호환 `.mod`는 이 작업 소스의 실제 경로를 가리킴. 현재 선택은 **HOK 원본 + 원본용 영어 번역**이며 RT56 테스트 구성 아님 |
| DLC·언어 | `disabled_dlcs=[]`; 소유 DLC 전체나 실제 RT56 실행 언어를 새로 입증하지 않음 |
| 외부 작업 경로 | `C:\hoi\test\hok-rt56-upstream-20261205-01\` |

외부 `baseline.json`은 선택 donor 25파일·기존 출력/조각·Git·설치 정보를, `host-fingerprint-before.json`은 RT56 28,749파일의 상대 경로·크기·SHA-256을 기록한다. 시작 상태는 최초 Git 조회로 확인했다. 이후 baseline capture 중 협업자가 추가한 새 직접 파일이 `initial_status`에 포함될 수 있으므로 이 필드를 최초 깨끗한 상태와 혼동하지 않는다. `donor/`와 `before/`는 이번 비교용 사본이며 활성 소스 캐시를 대체하지 않는다.

## 의도한 동작과 병합

`KOR_the_vanguard_of_asian_democracy`의 기존 정치력 150 보상을 원본의 군수공장 6개 + 국내 사건 선택의 4개로 바꾼다. 35일 기간·선행·후속·AI는 유지한다. 최초 6개 지급을 마친 뒤 국내 사건을, 추가 4개 지급을 마친 뒤 세계 뉴스를 보낸다. 점령·슬롯 부족으로 지급하지 못한 수량은 국가 변수에 남기고 7일 간격의 단일 대기 사건으로 재시도한다. 이미 완료된 중점의 소급 지급은 추가하지 않는다.

배분은 KOR 소유·완전 통제 국내 15주만 대상으로 한다. 우선순위는 경기525 → 평남527 → 함남918 → 충남1145 → 전남1150 → 경남1148 → 충북1149 → 전북919 → 경북920 → 강원1144 → 평북1151 → 함북1152 → 황남917 → 황북1153 → 제주1146이다. 원본의 네 배분 pass와 membership 조건 모두 같은 지역 대응을 적용한다. [ADR-0002](../decisions/0002-map-id-migration.md), [ADR-0006](../decisions/0006-korean-state-split-integration.md), [기존 분할 대응표](../data/HOK_KOREAN_STATE_SPLIT_PORT_MAPPING.json)를 따른다. 지도·기존 공장 총량·쓰시마1147·RT56 외국 주는 바꾸지 않는다. 이번 10개 공장 증가는 원본 콘텐츠의 의도된 보상 변경이다.

새 게임 한국은 일반·중견국·강대국 설정 모두 1936년형 잠수함 50척을 20/20/10의 세 전대로 받는다. 일반/중견국은 새 startup callback에서 지급하며, 강대국은 기존 해군 OOB를 불러온 직후 같은 helper를 호출한다. 이력의 eligible flag와 helper의 granted flag로 변경 전 저장의 무조건 지급·반복 호출의 중복 지급을 막는다. MTG/legacy 설계·OOB를 분리하며 기존 함명 목록을 재사용한다. MTG 어뢰 기술은 수상 어뢰관 II도 함께 해금한다는 원본의 부수 효과를 유지한다.

추가 함대의 province848은 donor/호환판 모두 같은 함남 해안 항구다. 호환판 부모 주는918, KOR 소유, 해군기지3으로 확인했다. state1028을 OOB에 복사하거나 province848을 state918로 바꾸지 않는다. 최종 함선 총량은 기존 OOB·선택 설정에 달렸으며 이번 소스 검사를 실제 엔진 수량 관측으로 쓰지 않는다.

## 출처·편집 위치·생성 담당

HOK 저작과 donor 기여를 보존한다. 신규 한국 전용 텍스트11파일은 ADD, 선택 DDS2개는 ASSET_COPY다. 기존 한국 중점·강대국 startup의 THREE_WAY_MERGE와 국가 이력의 OVERRIDE 분류는 유지하면서 기존 RT56 통합본에 최소 delta를 더한다. 같은 경로의 donor 전체 파일을 덮어쓰지 않는다.

| 대상 | 편집/출력과 소유권 |
|---|---|
| 중점 보상 | `src/runtime/common/national_focus/korea/147_focus_KOR_the_vanguard_of_asian_democracy/04_completion_reward.part` → 공통 조립의 `common/national_focus/korea.txt` |
| 신규 시작 자격 | `src/runtime/core/history/countries/KOR - Korea/002_persistent_initialization.part` → 공통 조립의 `history/countries/KOR - Korea.txt` |
| 강대국 후크 | 기존 `common/on_actions/gookppong_on_actions.txt`의 해군 OOB 직후. 기존 분할 writer와 명시된 후속 생성 계층으로 관리; donor helper036 전체 복사 제외 |
| 병기창 | `HOK_KOR_democratic_arsenal*`의 직접 effect2·trigger1·events1·GFX1·locale2·DDS2 |
| 잠수함 | `HOK_KOR_starting_submarines_effects.txt`, `HOK_KOR_starting_navy_on_actions.txt`, MTG/legacy OOB2 |
| 그림 원본 | [자산 provenance](../assets/democratic-arsenal/README.md), [원본 manifest](../data/HOK_KOREAN_DEMOCRATIC_ARSENAL_ASSET_MANIFEST.json). 선택 PNG2·DDS2는 원본 바이트 보존. AI 생성 가상 사진이며 기록 사진으로 표시하지 않음 |

기존 조립 manifest의 `baseline_sha256`는 **리팩터링 당시 선조**로 보존한다. 새 출력에 맞춰 과거 핀을 교체하거나 legacy writer 거부를 면제하지 않는다. 후속 콘텐츠의 정확한 입력·출력·역변환·원장은 이번 별도 계층에서 관리한다. 현재 편집 대응의 추가 기록은 [소스 인덱스](../data/HOK_RT56_REFACTOR_SOURCE_INDEX.json)의 후속 항목을 따른다.

## 표시·사용처 처리 대장

| 후보/분기 | 처리 | 기대 의미·근거와 확인 한계 |
|---|---|---|
| 중점 reward → start → continue | changed | 공개 tooltip으로6+4와 보류를 안내; 실제 지급 helper는 hidden_effect. 기존150정치력과 동시에 지급하지 않음 |
| 국내 사건1 → confirm | changed | 단일 선택에서4개를 한 번만 지급. 시작·선택·뉴스 flag는 내부 제어이며 공개 조건을 가리지 않음 |
| 숨은 사건3 → retry | changed | queued flag 제거 뒤 남은 수량만 재시도. 무제한 즉시 이벤트 루프 없음 |
| news2와 일반 확인 버튼 | changed | 세계 뉴스의 제목·본문·그림·선택지 제공. 다른 국가 UI의 실제 수신은 미검증 |
| 원본 state 목록 네 pass·membership | changed | 기존15주와 우선순위 보존,75개 참조의 지리 적응. Tsushima·해외 fallback 제외 |
| locale9키/채널·공용 pending 치환 | changed | 한국어/영어 역할, 수치·색상·`$KEY$`·`\n` 의미 대응. 원본 영어 채널의 한국어 본문 계약은 가져오지 않음 |
| 국내·뉴스 sprite → DDS | changed | 한국 소유 sprite2와 로컬 DDS2; 선택 PNG·AI 출처 보존. 기존 공유 UI 교체 없음 |
| eligible/granted·MTG/legacy·세 시작 설정 | changed | 신규 이력 자격·한 번 지급·기존 해군 로드 후 강대국 지급. 변경 전 저장에서 무조건 소급하지 않음 |
| OOB 항구848·기존 해군·함명 pool·장비 ID | intentionally retained | 함남 해안 항구 확인; RT56 장비 정의를 복사/재설계하지 않음 |
| 중점 선행·배치·35일·AI·타 중점/지원 결정 | intentionally retained | 완료 보상 이외 조립 바이트 유지. 해당 콘텐츠의 과거 실행은 이번 검증 아님 |
| 기존 완료 중점 소급·지도 변경·원본용 서브모드 | excluded | 이번 선택 delta에 없고 호환판 기존 계약 유지 |
| 활성 번역의 실제 우선순위·C0/C1 UI/효과/저장 | unresolved | 현재 플레이셋이 원본용. 설정 변경·출력 재배치 없이 소스 확인과 구분 |

## 검증·증거와 남은 항목

이번 필수 정적 범위는 원본 전후/포트 delta, 기존 조립 일치, 정확한 후속 출력, 기존 출력의 나머지 바이트 보존,15주 배분·항구·호스트 장비 schema, 한영 키/토큰/BOM, 중복 ID·상대 경로·DDS 크기·alpha, 반복/차단 분기의 독립 소스 평가와 전체 validator 전후 대조다. 실제 C0/C1 새 게임·UI·효과·저장은 별도 검증 대기다.

외부 `navy-source-validation.json`은49 PASS /0 FAIL의 소스 검사다. 여섯 시작×DLC 분기·이전 저장/반복 호출 guard·OOB별50척·20/20/10·고유 함명·설계·항구·RT56 장비 정의를 확인했다. 실행 엔진의 callback 순서·실제 함선 생성·전투·저장 결과를 입증하지 않는다. 강대국 후크는 후속 생성 출력과 따로 확인한다.

| 이번 확인 | 결과·증거·한계 |
|---|---|
| 편집 원본→출력 | `build_runtime.py --write`: 중점/이력2개 갱신. `--check`:227출력·12,609조각·0 stale |
| 병기창 source/표시 | `arsenal/source-consistency-review.json`:7 PASS /0 FAIL. 원본과 ordered AST 일치(승인된 주 대응 제외),9키/채널·BOM·동일 색상/치환/수치/줄바꿈. DDS2개 실크기·alpha 확인 |
| 병기창 예외 실행 모델 | `arsenal/port-source-evaluation.json`:70 PASS /0 FAIL·11개 합성 시나리오. **현재 포트 AST**로6→10·적격3주 재사용·점령/부분통제/외국 제외·잠긴 공간/물리 포화/과밀/예약 건설·6/4보류 회복·재호출·외국 시작·재시도 예약1개 유지 확인. 공간/예약 건설은 evaluator의 명시된 합성 가정이며 엔진 실행이 아님 |
| 후속16출력·원장 | `upstream_december_update.py --check`, `--ledger-check` 통과. 원본 source22·선조3·출력16 고정. 원장1596개 무관 행 원시 바이트 보존·기존3행 갱신·신규13행 추가 |
| 후속 계약 fixture | `december-contract-fixtures.json`:26 PASS /0 FAIL.3출력 왕복/멱등성, 알 수 없는 선조·경로·patch·source hash·원장 변경 거부와 기존 legacy writer의 거부 확인 |
| 전체 정적 전후 | `validation-before.log`:8 PASS /0 WARNING /88 ERROR → `validation-after.log`:10 PASS /0 WARNING /88 ERROR. `static-validation-comparison.json`의 새/제거 ERROR 문구0개. 새 raw 출력/원장 gate2개 PASS 추가. **전체 통과가 아니며** 이전 환경 입력 drift·기존 중복 현지화 등의88오류는 그대로 남음 |
| 최종 범위·보존 | `final-review.json`: RT56 28,749파일의 경로·크기·SHA-256 불일치0, 선택 donor25파일 불일치0, runtime 변경16경로가 allowlist와 일치, 활성 문서 링크 누락0, 읽은 외부 설정5개 변경0, Git HEAD 유지 |

`validation-before.log`는 후속 도구 계약을 연결하기 전의 실행이다. 신규 직접 파일 일부가 이미 추가된 상태에서 시작했고, 공통 조립/소스 편집은 병행 진행됐으므로 저장소 전체를 동결한 최초 실행으로 표현하지 않는다. 최초 깨끗한 Git 상태·기존 출력 사본·과거 기록의88오류와 구분한다. 수정 후 실행은 최종16출력과 후속 gate를 모두 포함하며 ERROR88개의 문구가 이 실행과 같음을 직접 대조했다. PowerShell 리다이렉션 로그는 UTF-16 BOM이므로 비교기는 해당 인코딩으로 읽었다.

RT56 Korean Translation은 현재도 `replace_path="localisation"`, Korean Language는 별도 descriptor를 갖는다. 설치된 두 번역 입력에서 신규 병기창·잠수함 prefix를 검색해 해당 정의를 찾지 못했다. 이것은 관련 소스 충돌 확인이며 실제 C1 로드 우선순위·새 문구가 화면에 보인다는 증거는 아니다. 일반판 영어 번역은 지원하는 호환판 구성에 포함하지 않는다.

신규 입력/후속 변환/원장 소유자는 [도구](../../tools/upstream_december_update.py)·[lock](../../tools/hok_december_update_lock.json)·[선택 입력 capsule](../upstream/hok-december-update-20261205/README.md)이다. `--apply-callback`은 검토한 기존 해군 OOB 분기 바로 뒤의 호출 한 곳만 생성했다. 기존 공통 조립의2출력과 이 callback 외에 이전 runtime 파일은 바꾸지 않는다. 소스 인덱스에 신규13파일·22정의와475개 한국 중점의 현 위치를 갱신했고, 리팩터링 당시 baseline·과거 source pin은 보존했다. `.gitattributes`는 capsule·신규 출력의 기존 LF/CRLF/혼합 바이트 계약을 명시한다.

영어 추가 과정에서 색상 기호가 일시적으로 `?Y`/`?!`로 기록된 것을 독립 바이트 검토로 발견해 실제 U+00A7 기호로 고쳤다. 최종 양 채널은 색상 기호10개와 치환·줄바꿈·수치 토큰이 대응한다. 이 수정 전 파일을 최종 검사 성공으로 보고하지 않는다.

원본 `docs/HOK_KOREAN_DEMOCRATIC_ARSENAL_PLAN.md`와 잠수함 incident의 실행·설정 복구·체크섬은 donor 소스의 이력이다. 이번 호환판 검증 수치에 합산하지 않는다. 과거 source cache·원본·호스트를 수정하지 않으며 이번 새 테스트 자료는 외부 작업 경로에 둔다.

현재 선택은 원본용 모드 두 개이므로 RT56 실제 동작 검증을 위해서는 별도로 승인된 C0/C1 플레이셋·설정 전환과 R0 대조가 필요하다. 실제 병기창6→10/보류·회복·선택/재호출·뉴스·한영 UI, 잠수함 여섯 분기·중복 차단·변경 전 저장 및 신규 저장 왕복은 미검증으로 남긴다. 정상 진행·장기 AI·1939·DLC 조합·멀티플레이도 보장하지 않는다.

기존 저장소 `tools/__pycache__/`의21파일·1,088,888바이트는 **정리 미결**로 그대로 보존했다. `.local-artifacts/`는 이번 관측에서 없었다. 이번 작업은 정리·패키징·Git 커밋/푸시·외부 발행을 수행하지 않는다.
