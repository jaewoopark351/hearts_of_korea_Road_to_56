# 2026-12-05 공산·파시즘 보상·문구와 병무청 소집 이식

**사진 후속:** 같은 날 원본의 새 입영통지서 그림을 선택하는 [후속 이식 기록](2026-12-05-mma-callup-photo-update-port.md)을 현재 사진 기준으로 읽는다. 아래 옛 행군 DDS·바닐라 동일성·35출력 검사 수치는 최초 이식 당시 결과로 보존한다. 소집 동작은 그대로다.

상태: **구현 반영 / RT56 게임 검증 대기**. 이 계층의 보상·표시·소집 수명주기·그림·생성 계약을 수정하거나 검증하기 전에 이 기록, [편집 안내](../HOK_RUNTIME_SOURCE_LAYOUT.md), [변경 영향 절차](../HOK_CHANGE_COVERAGE_REVIEW.md)를 읽는다. 원본에서 수행한 실행·UI·저장 검증은 호환판의 증거가 아니다.

## 범위와 현재 기준

사용자의 `C:\hoi\hearts_of_korea` 최신 업데이트 반영 요청을 구현 승인으로 적용했다. [이미 반영된 병기창·시작 잠수함](2026-12-05-hok-december-update-port.md) 이후의 공산·파시즘 중점 보상과 설명, 병무청 추가 소집·선택 그림을 이식한다. 원본·RT56·바닐라·번역 저장소·사용자 설정은 읽기 전용이다. 이번 작업은 커밋·푸시·패키징·업로드·사용자 플레이셋 전환을 수행하지 않는다.

| 기준 | 이번 읽기 관측 |
|---|---|
| 호환판 | `feat/korean-focus-update-20260922@4578624bac41d8ae7db46aabb13e32ca5c38c27b`, 시작 시 tracked/untracked 변경 없음 |
| HOK | `c67b3f58ce03fd8a2b40b6a279efdb9fa568f71c` 위 미커밋·미추적 업데이트 포함. HEAD만으로 새 내용을 식별하지 않음 |
| 영어 번역 입력 | 읽기 전용 `C:/hoi/Hearts of Korea English Translation Anime Modder's Edition`, `8f12d08001b99758dbb725fbf4476b6a61447909` 위 미커밋 번역. 선택10파일과 HEAD/status를 별도 capsule·manifest·잠금에 보존 |
| 설치 게임 | `Operation Postern v1.20.1.0.0fd1 (724a)`, 설치 launcher metadata. 이번 실행 checksum이 아님 |
| RT56 | Workshop `820260968`, manifest `5733458096425594575`, 설치 descriptor `1.20.*`. 외부 지문에 28,749파일의 경로·크기·SHA-256 보존 |
| 호환판 정체성 | 기존 item `3796816200`, descriptor `1.19.*`, RT56·Korean Language·RT56 Korean Translation 의존성 유지. 지원 버전 선언을 이번 설치 관측으로 바꾸지 않음 |
| 현재 사용자 구성 | HOK 원본 + 원본용 영어 번역, `settings.txt`의 `l_korean`, `disabled_dlcs=[]`. 실제 소유 DLC 전체·효과적인 로드 우선순위·RT56 시험 구성을 뜻하지 않음 |
| 물리 경로 | 외부 호환 `.mod`는 `C:/hoi/hearts_of_korea_Road_to_56`을 가리킴. 사용자 데이터는 `C:/Users/jaewo/OneDrive/문서/Paradox Interactive/Hearts of Iron IV` |
| 이번 증거 | `C:/hoi/test/hok-rt56-ideological-update-20261205-01/` 아래 baseline·사본·helper·보고서·DDS 미리보기. 활성 source cache와 구분 |

앞선 December capsule의 선택 donor 입력 중 실제 내용이 달라진 것은 중점과 관련 문서다. 병기창·잠수함의 기존 입력 핀과 구현은 유지한다. donor의 최신 커밋 이름을 근거로 이미 반영된 기능을 중복 지급하거나 전체 runtime 트리를 복사하지 않는다.

## 적용한 동작

| 중점/정신 | 이번 원본 delta | 보존 |
|---|---|---|
| `HOK_KOR_yeo_worker_peasant_congress` | 정치력150 대신 `HOK_KOR_yeo_worker_peasant_mandate`, 일일 정치력 +1.5 | 안정도 +10%p |
| `HOK_KOR_yeo_joint_service_accounts` | 정치력150 대신 별도 `HOK_KOR_yeo_cooperative_confidence`, 일일 +1.5 | 기존 범주·결정 해금 안내와 실제 해금 |
| `HOK_KOR_pak_capacity_reviews` | 정치력150 대신 `HOK_KOR_pak_production_mobilization`, 일일 +0.5 | 물자 재배정·생산 전환 결정 해금 |
| `HOK_KOR_pak_planning_secretariat` | 정치력150 대신 별도 `HOK_KOR_pak_central_plan_authority`, 일일 +0.5 | 진행·지도자 조건 |
| 계획행정 I / II | 고정 일일 정치력 +0.5 / 최종 +1.0 | 기존 생산효율 효과·I→II/직접II 경로 |
| `HOK_KOR_nrsc_manpower_register` | 인력25,000·정치력100 대신 인력175,000 | 선행·기간·AI |
| 병역행정 I / II | 기본 징병 비율 +5%p / 최종 +10%p | 기존 인구 계수 +20%/+30%와 동원 속도 +20%/+30% |
| `HOK_KOR_nrsc_manpower_coordination` | II 지급 직후 소집 계획 시작 helper와 공개 안내 추가 | I→II 교체/직접II 양쪽·다른 보상 |

네 신규 공산 정신은 독립 ID다. 서로 다른 정신의 일일 정치력은 함께 적용되며 I·II 업그레이드가 아니다. 공산정부 상실 시 취소하고 기존 완료 중점에 대한 소급 지급·정부 복귀 시 복원은 추가하지 않는다. 계획행정과 병역행정은 기존 I→II 교체를 유지하므로 I·II 수치를 합산하지 않는다. 징병법 자체를 바꾸지 않는다.

병무청 II 소집 계획은 `original_tag = KOR`·파시즘·필수 정신II 보유 상태에서 한 번 시작한다. 첫 통지는90일 뒤이며, 매회 수락은 인력100,000, 보류는0이다. 두 선택 모두 회차를 소비하고 **응답 후90일**에 다음 회차를 예약한다. 미응답 중에는 다음 통지를 겹쳐 예약하지 않는다. 최대5회이며 완료 후 정신II는 유지한다. 정권이나 필수 정신을 잃으면 영구 중단하고 복귀·정신 재지급으로 재시작하지 않는다. 이미 열린 창의 문구가 자동 교체된다고 가정하지 않으며, 종료 뒤 남은 어느 선택도 무지급·무예약으로 닫힌다는 최신 안내를 포함한다.

기존 완료 저장에 계획을 소급 시작하는 startup/load callback은 없다. 새 flag·변수·예약이 실제 저장에 보존되는지는 이번 호환판에서 확인하지 않았다. 새 체계를 원본의 구 저장·DLC·멀티플레이 검증 결과로 보장하지 않는다.

## 편집·출처·생성 담당

원본 HOK 저작·donor 기여와 기존 RT56 병합 출처를 보존한다. 신규 직접 텍스트13개는 `ADD`, 신규 사건 DDS1개와 변경 DDS2개는 `ASSET_COPY`다. 기존 중점은 `THREE_WAY_MERGE`, 두 정신 aggregate와 현지화는 기존 분류를 유지한다. RT56 세계·공유 modifier·공용 on_action 파일은 덮어쓰지 않는다.

| 대상 | 현재 편집 위치와 출력 |
|---|---|
| 보상6개 | `src/runtime/common/national_focus/korea/352_…`, `359_…`, `364_…`, `366_…`, `378_…`, `381_…`의 `07_completion_reward.part` → `common/national_focus/korea.txt` |
| 기존 정신4개 | `src/runtime/common/ideas/HOK_KOR_communist_development/`와 `HOK_KOR_fascist_mobilization/`의 해당 정의 조각 → 기존 aggregate2개 |
| 신규 정신4개 | `common/ideas/HOK_KOR_political_mobilization__00[1-4]_*.txt`, 직접 정의 |
| 소집 수명주기 | `common/scripted_effects/HOK_KOR_mma_callup_effects.txt`, 대응 scripted trigger·on_action·`events/HOK_KOR_mma_callup.txt` |
| 기존 표시16출력 | `src/runtime/presentation/localisation/english/`·`korean/`의64조각 → 기존8쌍. 원본의 공통 한국어 본문 계층을 가져오지 않음 |
| 신규 표시 | `HOK_KOR_political_mobilization`·`HOK_KOR_mma_callup`의 영어/한국어 직접 파일4개 |
| 그림 | [선택 출처·공개 크레딧](../assets/mma-callup-update-20261205/README.md), [manifest](../data/HOK_RT56_MMA_CALLUP_ASSET_MANIFEST.json), 기존 정신 sprite2개·새 사건 sprite1개 |
| 재현 계약 | [후속 도구](../../tools/upstream_ideological_update.py)·[lock](../../tools/hok_ideological_update_lock.json)·[선택 입력](../upstream/hok-ideological-update-20261205/README.md) |

원본의 분할 정신4파일을 aggregate와 함께 적재하면 같은 ID가 중복된다. 따라서 해당 내용은 기존 조각에만 반영했고 기존 aggregate 경로를 유지했다. 기존 조립 manifest와 baseline 핀을 새 내용에 맞춰 바꾸지 않는다. 이번 후속 계층은 정확한 이전/최종 바이트만 변환·역변환하며, 먼저 현재 출력 전체를 별도 검사한다. 알 수 없는 변경을 과거 선조로 인정하거나 전역 파일 읽기를 치환하지 않는다. 기존 writer의 쓰기 거부도 유지한다.

[소스·기능 대응](../data/HOK_RT56_REFACTOR_SOURCE_INDEX.json)에 신규14파일과 scripted effect25·trigger17·사건10의52정의를 추가하고475한국 중점의 현재 위치를 갱신했다. 이전 리팩터링 선조·December 출처는 보존한다.

## 표시·호출·분기 처리 대장

| 후보 | 처리 | 기대 의미와 근거·한계 |
|---|---|---|
| 공산 보상4개·기존 정신I/II | changed | 일시 정치력과 독립 일일값을 구분. 공산정부 상실 취소와 기존 생산효과·해금 유지 |
| 파시즘 명부·병역행정I/II | changed | 즉시175,000, 기본 비율5/10%p, 상대계수20/30%, 동원속도를 별개로 표시 |
| II 완료의 swap/direct 두 경로 | changed | 둘 다 지급 직후 동일 begin. 기존 기완료 저장에 별도 load 지급 없음 |
| begin→숨은11..15→표시1..5→수락/보류 | changed |90일 예약·응답 후 다음 예약·최대5·중복 차단. 수락100k/보류0·AI100/0 유지 |
| II on_remove·government_change | changed | 국가 소유 flag/변수·영구 종료·이미 열린 선택의 무보상 처리. 일일 전세계 순회 없음 |
| 내부 shown/resolved/scheduled/popup·집계 변수 | intentionally retained | 숨은 처리·중복 제어. 공개 회차/효과/종료 안내를 제공하고 원시 내부 ID의 별도 번역은 추가하지 않음 |
| 기존 이름·설명261키/채널 | changed | 공산131·파시즘130. 연결 정신·결정·범주·공유 연구 이름과 수명/환급/취소 안내까지 의미·토큰 대응 |
| 신규 정신8·소집24키/채널 | changed | 한국어는 donor, 영어는 대응한 기존 번역의 실제 영어. BOM·header·색상·치환·줄바꿈 보존 |
| 기존 sprite→정신DDS2·사건→신규sprite/DDS | changed | 한국 전용 로컬 파일·동일 ID. KOGL 태극/OFL 글자/허용된 기존 프레임, 바닐라 행군 그림 출처 구분 |
| 나머지 중점·결정·지도·AI·병기창·잠수함 | intentionally retained |6보상 밖 ordered focus AST·기존 정신 밖 delta 보존. 지리 참조나 map ID 추가 없음 |
| 일반판 영어 서브모드·donor 전체 트리·과거 시험 파일 | excluded | 호환판 자체 영어와 RT56 소유권 유지. 원본의 runtime 성공을 호환판 증거로 가져오지 않음 |
| 실제 번역 override·UI·예약 실행·callback 순서·저장·AI | unresolved | 현재 원본용 플레이셋을 변경하지 않음. 소스·합성 결과와 실제 엔진 증거를 구분 |

이번 작업은 중점 좌표·선행·기간·배타 조건·AI를 바꾸지 않는다. 공산·파시즘의 정치적 선언과 병무 통지서의 구체적 어조를 영어에도 유지하며 호환판의 기존 만주/주 안내 등 비대상값은 보존한다. 수치·대상·비용·취소·회차 소모를 서술 변경으로 지우지 않는다.

## 실제 수행한 확인과 남은 항목

필수 소스 범위는 원본 delta/현재 포트 대조, 전체 ordered focus 보존, 정신 upgrade와 새 정신, 소집 전체 호출·중복/중단 분기, 타국/필수 정신 차단, 한영 의미·운영 안내·토큰·BOM, ID·sprite/payload 충돌, 생성 원본/출력·과거 계약·원장·입력 보존과 전체 validator 전후 대조다. HOI4 실행·외부 설정 변경은 수행하지 않는다.

| 확인 | 실제 결과와 증거 |
|---|---|
| 편집 원본→출력 | `build_runtime.py --write`:19출력 갱신. `--check`:227출력·12,609조각·0 stale |
| 독립 소스/합성 실행 | `audit/source-and-synthetic-validation.json`:110 PASS /0 FAIL,19시나리오. 현재 포트 AST의25효과·17조건 전부 실행.475중점 ID·순서와6보상 밖 ordered AST 보존, 두 aggregate의 지정 delta 밖 AST 보존,4신규 정신의 donor 일치,46새 helper/trigger/idea와10사건의 고유성·RT56 충돌 부재 확인 |
| 합성 예외 |5수락500k·5보류0·혼합300k·미응답·중복·조기/잘못된 호출·타국/비파시즘/II부재·swap/directII·열린/예약 상태의 정권/정신 상실·복귀 차단·기완료 저장 비소급. 이는 소스 해석기의 합성 실행이며 엔진 tick·UI·실제 저장 검증이 아님 |
| 한영 표시 | `localisation-artwork/localisation-validation.json`:687 PASS /0 FAIL. 기존261값/채널·신규32키/채널,293쌍의 보호 토큰·운영 안내·BOM·비대상 바이트 보존. 설치 RT56·KL·RTK의 대상293키에 같은 정의 없음(`active-provider-candidates.json`). 실제 로드/UI 증거 아님 |
| 그림 | DDS2개60×68·사건210×176·alpha·기존 sprite/로컬 새sprite 연결, 선택 원본 바이트 일치. 기존 프레임/배지 유지와 중앙 소재 밖 RGBA 차이0을 확인하고 실제 크기로 판독. 별도 이미지 생성·재인코딩 없음 |
| 후속 계약 | `successor-contract-fixtures.json`:149 PASS /0 FAIL. 현재35출력·158개 한정 편집,21선조 왕복/멱등성·미등록 선조/경로/입력/영어 출처/원장 변조 거부·legacy 쓰기 거부 확인. 새 `--check`/`--ledger-check`와 기존 December 양 검사 통과 |
| 통합 원장 | `successor-ledger-raw-preservation.json`:1,612행→1,626행,21기존행 갱신·14신규행. 무관1,591행 원시 CSV 바이트 동일. 기존 출처·분류·과거핀 유지 |
| 독립 도구·위치 검토 | `audit/tooling-and-index-review.json`:최종1,089 PASS /0 FAIL. 후속/역변환·현재 도구 지문5개·과거핀 보존,475호환판/475원본 중점의 바이트 범위·신규52정의 위치·527발생위치 문자열과35최종 해시 확인 |
| 전체 정적 | `validation-before.log`:10 PASS /0 WARNING /88 ERROR → `validation-after.log`:12 PASS /0 WARNING /88 ERROR, 둘 다 exit1. 신규raw/원장 gate2개 추가.87오류 문구 동일,1개 gate의 최초 중단 입력은 아래와 같이 별도 판정. **전체 통과 아님** |
| 최종 범위·보존 | `final-review.json`:RT56 28,749파일·선택HOK88파일 지문 불일치0, 변경runtime35경로가 allowlist와 일치, 외부 설정/descriptor 지문 차이0, source-index의 과거 baseline/size 차이0, 활성 수정문서의 누락 링크0, Git HEAD 유지 |

전체 정적 오류의 원문 대조는 `static-validation-comparison.json`에 남긴다. expansion gate는 수정 전 `fission host/schema drift: common/national_focus/australia.txt`, 수정 후 `democratic current host/schema drift: …/launcher-settings.json`에서 먼저 중단했다. 문구가 바뀐1건을 동일 문구나 새 오류0으로 계산하지 않는다. `static-failure-detail-review.json`은 두 불일치가 기존 source pin과 현 설치 간 차이임을 확인한다. Australia는 이번 전후 지문이 같은 RT56 입력이고, launcher metadata도 작업 전후 SHA-256이 같다. 관련 기존 lock3개는 작업 시작 사본과 바이트가 같고 HEAD의 pin값·JSON과 같다. 기존 checkout CRLF와 Git LF의 원시 바이트 동일성을 주장하지 않으며 이번 후속 계층에서 핀을 완화하지 않았다. 기존 두 실패 중 어느 입력에서 먼저 중단됐는지와 실제 새 게임 결함은 구분한다.

인덱스 독립 검토에서475한국 중점 중342개의 위치가 UTF-8 바이트 대신 디코딩한 문자 수로 계산된 것을 발견했다. 게임 파일은 바꾸지 않고 호환판/원본 양쪽의 현재475위치를 실제 바이트 범위로 바로잡았다. 최초 실패와 교정은 외부 `audit/source-index-initial-findings.json`, `source-index-byte-span-correction.json`에 분리 보존하며 아래 최종 도구/인덱스 검토를 따른다. 이 교정을 게임 동작 수선으로 표시하지 않는다.

`validation-before.log`는 후속 계약을 연결하기 전에 시작한 실행으로 **10 PASS /0 WARNING /88 ERROR**, exit1이다. 실행 중 소스 편집이 병행되었으므로 저장소 전체가 동결된 최초 검사로 표시하지 않는다. 최초 깨끗한 Git 상태·외부 이전 바이트 사본과 기존 December 검사의 같은88오류를 별도 근거로 보존한다. 기존 환경 source drift·중복 현지화 등의 문제를 이번 범위에서 임의로 수선하거나 핀을 완화하지 않는다.

현재 RT56 Korean Translation의 `replace_path="localisation"`과 별도 Korean Language 의존성을 유지한다. 관련 키가 설치 번역에 없다는 소스 검색만으로 실제 유효 우선순위나 UI 표시를 통과 처리하지 않는다. C0/C1 새 프로세스의 정신·중점/결정·각 소집 선택/회차 안내·정권/정신 상실 후 열린 창,90일 자연 예약·AI·새/이전 저장 왕복은 이번 호환판에서 **미검증**이다. 장기 균형·DLC 조합·1939·멀티플레이도 보장하지 않는다.

기존 저장소 `tools/__pycache__/`의21파일·1,088,888바이트는 **정리 미결**로 그대로 두었다. `.local-artifacts/`는 이번 관측에서 없었다. 이번 helper·보고서·사본·미리보기는 외부 작업 경로에 두고 활성 source cache·과거 아카이브를 바꾸지 않는다.

## 구조 문서와 다이어그램

[콘텐츠 호출 설명](../architecture/content-flow.md), [수명주기 설명](../architecture/load-and-lifecycle.md), [생성 담당 설명](../architecture/source-and-generation.md)에 이번 구체 경로를 추가한다. D05는 기존 대표 경로의 선택도이며 전체 모듈 전수도가 아니다. D14/D21은 country event·예약·flag/변수·callback·저장 구분, D08/D20/D22는 선택 snapshot·후속 finalizer·raw 확인·정확한 역사 역변환·원장이라는 일반 관계를 이미 표현한다. 해당 그림의 기존 관계·표시 체계가 바뀌지 않으므로 Mermaid 정본·항상 다크 파생물·갤러리는 유지한다. donor의 같은 번호 도표를 호환판 번호 위에 덮어쓰지 않는다.
