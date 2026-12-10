# 대한민국 1936년형 잠수함 증원·일반 시작 수정·전대 배치

> **최신 상태 · 2026-12-10:** **20척씩 5전대, 총 100척**의 증원 구성은 유지한다. [시작 설계의 국가 이력 이관](#design-history-20261210)이 최신 초기화 경로이며, 수량·함명 구성은 [100척 증강 후속](#reinforcement-100-20261209)을 따른다. 아래 50척 구현·실제 실행 관측은 당시 소스의 이력이며, 현재 100척이나 설계 이관의 실행 증거로 재사용하지 않는다.

## 범위와 기준

- 사용자는 기존 함명과 무작위 함명을 재사용하여 **1936년형 잠수함 50척 추가**를 승인했다. 앞서 논의한 **`GOOKPPONG_ENABLED` 강대국 대한민국**에 적용하며, 일반·중견국 시작과 기존 함선의 성능은 유지한다.
- 의도는 일본 수송로와 해군 운용에 부담을 주는 통상파괴 전력 보강이다. 제해권 확보나 일본 상대 전투 성과를 입증한 기록이 아니다.
- 시작 소스: `C:\hoi\hearts_of_korea`, branch `feat/korean-focus-expansion-ai`, HEAD `9346b3588ff1b08e1a57b1d392ce078ad6110933`. 시작 시 작업 트리는 깨끗했다.
- 이번 첫 실행에서 설치본 **`Operation Postern v1.20.1.0.0fd1` / 체크섬 `c872`**를 확인했다. 수량 수정 후 프로세스를 완전히 재시작한 두 번째 실행의 메뉴 체크섬은 **`cc49`**다. 두 실행은 소스가 다른 별도 관측이다. 이전 [리팩토링 실행 기록](2026-12-03-project-refactoring.md)의 결과를 이번 결과로 옮기지 않으며 descriptor의 `1.19.*`도 별도 선언값이다.
- 작업 방법은 [런타임 원본 안내](../HOK_RUNTIME_SOURCE_LAYOUT.md), 범위와 표시 경로 검토는 [변경 영향 검토 절차](../HOK_CHANGE_COVERAGE_REVIEW.md)와 [현지화 검토 스킬](../../.agents/skills/hok-localisation-review/SKILL.md)을 적용했다.

## 실제 입력과 보존 위치

게임 사용자 데이터 원본은 `C:\Users\jaewo\OneDrive\문서\Paradox Interactive\Hearts of Iron IV\`이다. 실행 전 설정·로그·소스의 증거 사본과 이번 보조 출력은 **`C:\hoi\test\korean-submarines-50-20261204\`**에 둔다.

| 외부 작업 경로 | 역할 |
|---|---|
| `source-before\common\scripted_effects\` | 아래 두 helper의 수정 전 원본 사본. 저장소가 계속 편집 원본이며 사본을 게임 입력으로 사용하지 않는다. |
| `run1-amount-failure-source\common\scripted_effects\` | 첫 실행에서 1척만 생성된 `amount = 50` 구현의 helper008·036 사본. 초기 원본과 수정 후 재시험 소스를 구분. |
| `user-data-before\` | 실행 전 `dlc_load.json`, `gameplaysettings.txt`, `pdx_settings.txt`, `settings.txt` 보존 사본 |
| `logs-before\` | 새 실행 전 사용자 데이터 로그의 증거 사본 |
| `runtime-assembly-check.txt`, `static-validation.json` | 첫 실행 전 조립 확인과 **51 PASS / 0 FAIL** 소스 검사. 단일 `amount` 호출의 실제 수량은 입증하지 못한 초기 자료. |
| `runtime-assembly-check-final.txt`, `static-validation-final.json` | 개별 생성 50회로 수정한 뒤 조립 확인과 **55 PASS / 0 FAIL** 소스 검사. 첫 실행 자료와 구분. |
| `saves-before.json`, `test-game-pid.txt` | 기존 저장 목록과 이번 시험 프로세스 식별 자료 |
| `screenshots/`, `logs-run1-amount-failure/`, `logs-run2-final/`, `log-review-final.json` | 실패한 첫 실행과 최종 새 게임의 화면·로그·한정된 오류 비교. 사용자 데이터의 원본 로그와 구분. |
| `settings-restoration.json` | 시험 종료 후 설정 4개와 실행 전 사본의 바이트 해시 대조 |
| `save-preservation-final.json` | 기존 저장 208개의 이름·크기·수정 시각(밀리초 정밀도) 대조. 변경 전 전체 저장의 내용 해시를 확보한 자료는 아님. |
| `runtime-outcome-final.json` | 최종 실제 수량·모듈 관측의 적용 범위·함명·검증 한계·종료 결과를 묶은 인계 색인 |

실행 전 `dlc_load.json`에는 다음 네 pointer가 순서대로 선택되어 있었고 `disabled_dlcs`는 빈 목록이었다. 이는 소유 DLC 전체의 검증 결과가 아니다.

이번 실행에서 **DLC 38개, 모드 4개, 게임 언어 한국어** 구성을 확인했다.

| pointer | 실제 소스 경로 |
|---|---|
| `mod/hearts of korea.mod` | `C:/hoi/hearts_of_korea` |
| `mod/Hearts of Korea the greatest.mod` | `C:/hoi/Hearts-of-Korea-the-greatest` |
| `mod/Hearts of Korea anime.mod` | `C:/hoi/Hearts-of-Korea-anime` |
| `mod/hearts_of_korea_korean_names.mod` | `C:/hoi/hearts_of_korea_korean_names` |

함명 서브모드는 `history/units/KOR_1936_naval_{mtg,legacy}.txt`와 `gookppong_KOR_naval_{mtg,legacy}.txt`를 같은 상대 경로로 제공한다. 따라서 본체 OOB에만 50척을 추가하면 활성 서브모드의 OOB가 그 변경을 덮어쓸 수 있다. 기존 OOB를 그대로 로드한 **다음**에 국가 효과로 증원하여 이 충돌을 피한다. 외부 모드와 함명 목록은 수정하지 않았다.

## 구현과 근거

수정 생산 파일은 다음 **직접 편집 helper 두 개**다. 두 파일 모두 런타임 manifest의 조립 출력에 없으며 [현행 소스 인덱스](../data/HOK_RUNTIME_SOURCE_INDEX.json)에 이미 매핑되어 있다. 국가 이력 조각·manifest·OOB는 변경하지 않았다.

| 파일 | 변경 |
|---|---|
| [연구·설계 helper008](../../common/scripted_effects/HOK_refactor_startup_gookppong_on_actions_KOR_02_008_research_and_dlc.txt) | MTG 분기에 어뢰 II 기술과 별도 설계 추가. legacy 분기에 같은 이름의 기본 1936년형 설계 추가. |
| [함대 helper036](../../common/scripted_effects/HOK_refactor_startup_gookppong_on_actions_KOR_02_036_armed_forces.txt) | 각 DLC 분기의 기존 `load_oob` 직후 이름·`amount` 없는 `create_ship`을 50회 순서대로 실행. 단일 호출의 수량 불일치를 실제 실행 후 수정한 구성. |

호출자는 기존 `common/on_actions/gookppong_on_actions.txt`의 `GOOKPPONG_ENABLED` 분기이며 KOR 국가 scope에서 helper008이 helper036보다 먼저 실행된다. 기존 호출·효과·순서·CRLF와 `Type VII-K Class` 설계를 유지하고, 새 변경에는 `#20261204_kpopmodder:` 주석을 남겼다.

| 구성 | MTG | MTG 미사용 |
|---|---|---|
| 새 설계명 | `Type VII-K Class 1936` | 동일 |
| 선체 | `ship_hull_submarine_2` | `submarine_2` |
| 무장·엔진 | 고정·후방 어뢰 슬롯 각각 `ship_torpedo_sub_2`, 엔진 `sub_ship_engine_2` | 모듈·추가 업그레이드 없는 기존 1936년형 기본값 |
| 설계의 함명 그룹 | 기존 `KOR_FISH` | 기존 `KOR_SS_HISTORICAL` |
| 추가 호출 수 | 개별 `create_ship` 50회 | 개별 `create_ship` 50회 |

`KOR_FISH`는 기존 무작위 어류 함명 목록이며 새 설계의 디자이너·후속 생산용 선택으로 등록했다. **startup `create_ship`이 이 그룹을 사용한다고 단정하지 않는다.** 최초 실행의 실제 생성 함명은 `ROKS SS-41`이었으므로 국가 기본 함명 체계의 SS 번호를 선택한 것으로 관측했다. legacy의 `KOR_SS_HISTORICAL`은 `ship_hull_submarine`과 `submarine`을 모두 대상으로 명시한다. 사용자가 허용한 기존 함명 체계 재사용을 유지하며 이름·현지화 키·목록을 새로 만들거나 별도 무작위 선택 코드를 추가하지 않았다.

설치 원본 `documentation/effects_documentation.html`의 `create_ship` 항목은 COUNTRY scope, 선택적인 `name`·`creator`, `amount`와 예비 함대 배치를 설명한다. 그러나 **아래 첫 실행은 `amount = 50`의 수량 설명과 달랐다.** 최종 소스는 그 인자에 의존하지 않는다. `events/BFTB_Bulgaria.txt`에는 이름을 생략한 개별 잠수함 생성 사례가 있다. 선체·슬롯·기술연도는 설치 원본 `common/units/equipment/ship_hull_submarine.txt`, `common/units/equipment/modules/00_ship_modules.txt`, `common/technologies/MTG_naval.txt`, `MTG_naval_Support.txt`를 확인했다. 원본 설치본은 읽기 전용으로 유지했다.

MTG의 `improved_ship_torpedo_launcher` 해금은 같은 설계의 재생산을 위한 변경이다. 이 기술은 **수상함 어뢰관 II도 함께 해금**한다. 이 부수 효과는 강대국·MTG 분기에만 한정되며 일반·중견국 시작 연구는 변경하지 않는다.

## 변경 영향 대장

| 판정 | 대상과 근거 |
|---|---|
| **changed** | 강대국 helper008의 새 설계·MTG 어뢰 II 해금, helper036의 DLC별 50척 생성. 새 게임 초기화 경로에 통합. |
| **intentionally retained** | 기존 `Type VII-K Class`와 배치 함선, 기존 OOB·함명 서브모드·무작위 이름 풀·한국어 표시 경로. 기존 효과·호출 순서 유지. |
| **intentionally retained** | 일반·중견국 시작. 두 helper의 기존 호출자가 강대국 옵션에 한정되므로 새 증원 경로를 추가하지 않음. |
| **intentionally retained** | 기존 아키텍처 도표. 기존 startup→국가 helper→OOB/효과 관계와 물리 파일 경로가 유지되므로 그림을 변경하지 않음. |
| **excluded** | 주·프로빈스·지도 변경. 새 효과는 COUNTRY scope이고 `848` 등 위치 참조를 추가하지 않음. 기존 저장 자동 이관·전투 AI·전대 재편·다른 함종 보상도 범위 밖. |
| **changed / 확인** | 최종 MTG 새 게임에서 예비 잠수함 50척·전체 잠수함 95척·전체 함선 164척과 기존 SS 번호 자동 함명 사용을 관측. 아래 화면 증거 참조. |
| **unresolved** | 일반/중견국 실제 진행, legacy 실행, 저장 재로드와 장기 통상파괴 성과. 소스 대조를 실행 결과로 대신하지 않음. |

## 검증 상태와 남은 범위

- **초기 소스/조립 확인:** 첫 실행 전 `static-validation.json`은 **51 PASS / 0 FAIL**, `runtime-assembly-check.txt`는 **174 outputs, 12618 fragments, 0 stale**이었다. `git diff --check`도 통과했다. 이는 아래 수량 결함을 발견하기 전 결과이며 `amount = 50`의 실행 성능을 입증하지 못했다.
- **초기 독립 소스 검토:** 다른 에이전트가 두 생산 diff, 강대국·DLC gate, 국가 scope, 설계 생성 선행, 기존 효과 보존과 직접 편집 위치를 읽기 검토했다. 소스 검토는 `amount`의 실제 실행 수량과 기본 함명 선택을 입증하지 못했다.
- **첫 실행 실패 확인:** 네 모드를 선택한 강대국 대한민국 새 게임에서 예비 함대에 **1척만 생성**되었고 총 함선 **115척**, 잠수함 **46척**이었다. 생성 함명은 `ROKS SS-41`이었다. 증거는 외부 작업 폴더의 `screenshots/run1-amount50-created-one.png`, 당시 소스는 위 `run1-amount-failure-source\`에 보존했다.
- **수량 수정:** helper036의 MTG·legacy 분기 각각에서 `amount = 50` 한 호출을 이름·`amount` 없는 동일 설계 생성 호출 **50회**로 교체했다. helper008과 기존 효과는 이 수정에서 변경하지 않았다. 아래 최종 MTG 새 게임에서 실제 50척 생성을 확인했다.
- **수정 후 소스/조립 확인:** `static-validation-final.json`은 **55 PASS / 0 FAIL**, `runtime-assembly-check-final.txt`는 **174 outputs, 12618 fragments, 0 stale**이다. 구문·범위·보존·호출 수 확인을 실제 게임의 수량·표시·저장 증거와 구분한다.
- **최종 새 게임 효과·UI 확인:** 완전 재시작한 `cc49` 실행에서 1936년 1월 1일 12시, 강대국 규칙을 정상 선택해 대한민국을 시작했다. 강제 효과나 재로드 명령 없이 **기존 114척 + 신규 50척 = 164척**, **기존 잠수함 45척 + 신규 50척 = 95척**, 예비 함대 **50척**을 관측했다. `screenshots/run2-submarines95-reserve50.png`, `run2-fleet164-newnames-start.png`에 수량과 `ROKS SS-41`–`SS-45` 표시가 있다. 전체 50개 함명의 중복 여부를 별도로 전수 열람한 것은 아니다.
- **설계 UI 확인:** 첫 실행의 동일한 helper008 설계에서 어뢰관 II 두 모듈·엔진 II, 설계 어뢰공격 34.0·속도 18.0kn·가시성 19.3을 실제 확인했다(`screenshots/run1-design-modules.png`). 개별 미숙련 함선의 어뢰공격 표시는 30.6이었으며 설계 기본값과 구분한다. 수량 수정에서 helper008 바이트는 그대로 유지했고 최종 50척의 목록도 같은 설계명을 표시했다. 이를 실제 해전 성과나 AI 운용의 증거로 확대하지 않는다.
- **로그:** 최종 로그는 `logs-run2-final/`, 대조는 `log-review-final.json`에 있다. 마지막 게임 날짜는 1936.01.01.12이며 수정 helper·신규 설계·선택 모듈·함선 생성 명령을 지목하는 오류는 없었다. 다른 기존 메시지 29행·21종은 첫 실행과 동일했고 별도 로그 이름 변경 실패도 실행 전 자료에 있었다. 전체 무오류나 기존 경고의 원인을 입증한 것은 아니다.
- **설정·저장 한계:** `save_as_binary`를 바꾸려던 `WriteAllText`는 접근 거부로 실패했고 기본 `save_as_binary=yes`가 유지됐다. 보안 설정은 변경하지 않았다. 실행 중 `graceful_exit=no` 차이는 종료 후 없어졌으며 설정 4개 모두 실행 전 사본과 바이트 해시가 일치했다(`settings-restoration.json`; 덮어쓰기 복원이 필요하지 않았다). 저장 창에서 고유 시험 이름을 입력하려 했으나 자동 입력이 실제 필드에 반영되지 않아 저장 버튼을 누르지 않고 취소했다(`screenshots/run2-save-name-input-unresponsive.png`). 새 저장·재로드와 기존 저장 호환은 미검증이다.
- **종료·보존 확인:** 두 시험 게임을 정상 종료했고 최종 HOI4 프로세스는 0개였다. 기존 저장 208개는 추가·삭제·이름·크기·기록한 정밀도의 수정 시각 변화가 없었다(`save-preservation-final.json`). 저장의 전체 내용 해시 보존까지 확인한 것은 아니다. Steam의 실행 중/중지 중 표시가 남아 정상 Stop을 시도했고, 다른 실행 게임과 대기 다운로드가 없고 네트워크·디스크 0bps인 것을 확인한 뒤 Steam 메뉴의 정상 종료·재시작을 수행했다. 최종 라이브러리의 초록 **플레이** 버튼을 직접 확인했다(`screenshots/final-steam-play.png`). 사용자 앱을 강제 종료하지 않았다. 시험·진단 자료는 위 외부 작업 경로에만 만들었으며 저장소에 새 시험 산출물을 넣지 않았다.
- legacy 실행, 일반/중견국 회귀, 기존 저장 호환, 장기 밸런스·AI·멀티플레이는 이 소스 검토로 입증되지 않는다. 기존 저장에 자동으로 50척을 지급하는 별도 이관 코드는 추가하지 않았다.
- 커밋·푸시·업로드·외부 발행은 하지 않았다.

<a id="normal-start-correction-20261204"></a>

## 일반 대한민국 시작 누락 수정 후속 · 2026-12-04

### 확인된 범위 오류와 현재 기준

사용자가 제공한 1936년 1월 2일 08시 화면에는 전체 함선 **21척**, 기존 잠수함 **5척**이 표시됐다. 이는 본체의 일반 시작 편제와 같고, 앞선 증원이 `GOOKPPONG_ENABLED` 강대국 callback에만 연결돼 일반 시작에서는 실행되지 않는 소스와 대응한다. **root가 사용자의 적용 범위를 강대국 옵션으로 잘못 한정한 오류**다. 이전 강대국 새 게임의 50척 지급 관측은 이 일반 시작 누락을 반증하지 않는다.

현재 요구는 일반·중견국·강대국 대한민국 새 게임 모두에 같은 1936년형 잠수함 **50척을 한 번만 추가**하는 것이다. 기존 함선·설계·함명 목록과 다른 국력 보상은 유지한다. 작업 시작 HEAD는 계속 `9346b3588ff1b08e1a57b1d392ce078ad6110933`이며, 앞선 미커밋 작업을 보존하고 필요한 경로로 이관했다. 후속 작업의 수정 전 사본·조립 기록·검사 자료는 **`C:\hoi\test\korean-submarines-normal-start-20261204\`**에 둔다. 이 폴더의 `source-before/`에는 이전 작업 상태의 helper008·036과 국가 이력 조각, 이 문서의 수정 전 사본을 보존했으며 앞선 시험 폴더는 변경하지 않았다.

이번 읽기 확인 시 선택된 구성은 **HOK → Hearts of Korea English Translation Anime Modder's Edition** 두 모드다. 앞선 네 모드 시험과 다른 구성이다. 현재 번역 소스의 관련 경로와 `replace_path`를 대조했으며, 아래 새 파일·helper·국가 이력 경로를 덮어쓰는 관련 정의나 대체 경로는 확인되지 않았다. 이를 실제 실행에서 모든 번역·이름 표시가 검증됐다는 뜻으로 확대하지 않는다.

### 수정한 원본과 호출 경로

| 입력·경로 | 현재 처리와 보존 근거 |
|---|---|
| [공용 잠수함 효과](../../common/scripted_effects/HOK_KOR_starting_submarines_effects.txt) | 새 직접 정의 `HOK_KOR_add_starting_submarines`. 설계·기술·이름 없는 개별 생성 50회를 DLC별로 한곳에 두고, 앞서 실제 지급을 확인한 모듈 구성을 유지한다. `amount` 인자에 의존하지 않는다. |
| [일반·중견국 startup](../../common/on_actions/HOK_KOR_starting_navy_on_actions.txt) | `NOT GOOKPPONG_ENABLED` 조건에서 KOR 국가 scope로 공용 효과를 호출한다. 다른 callback 파일의 선후 순서를 전제로 하지 않는다. |
| [강대국 helper036](../../common/scripted_effects/HOK_refactor_startup_gookppong_on_actions_KOR_02_036_armed_forces.txt) | 기존 DLC별 해군 OOB 로드가 모두 끝난 뒤 공용 효과를 한 번 호출한다. 기존 강대국 SS-1–40 로드 뒤 자동 함명을 선택하며 일반·중견국 callback에서는 제외돼 중복 지급하지 않는다. |
| [강대국 helper008](../../common/scripted_effects/HOK_refactor_startup_gookppong_on_actions_KOR_02_008_research_and_dlc.txt) | 앞서 추가한 잠수함 설계·기술 블록을 공용 효과로 옮기고 이전 작업 전 원본 바이트로 복원했다. 기존 강대국의 다른 연구·설계·효과 순서는 유지한다. |
| [국가 이력의 편집 조각002](../../src/runtime/core/history/countries/KOR%20-%20Korea/002_persistent_initialization.part) → [게임용 KOR 국가 이력](../../history/countries/KOR%20-%20Korea.txt) | 새 게임에 `HOK_KOR_starting_submarines_v1_eligible`을 설정한다. 기존 조각 바이트와 끝 경계를 유지해 추가했고, manifest는 그대로 둔 채 기존 국가 이력 출력 하나만 다시 조립했다. 생성 출력을 직접 편집하지 않았다. |

공용 효과는 **eligible 존재 AND granted 부재**를 확인한다. 50척 생성 후 `HOK_KOR_starting_submarines_v1_granted`을 남겨 같은 초기화가 반복돼도 다시 지급하지 않는다. 이전 저장에는 새 국가 이력의 eligible 표식이 없으므로 자동 지급하지 않는다. MTG는 앞선 선체 II·어뢰관 II 두 모듈·엔진 II와 `KOR_FISH` 설계를 유지하고, legacy는 `basic_submarine` 해금 후 `submarine_2`·기존 `KOR_SS_HISTORICAL`을 사용한다. MTG 어뢰 II 기술이 수상함 어뢰관 II도 해금하는 부수 효과는 이제 해당 새 게임의 공용 증원에 따라 적용된다.

함명 풀과 외부 번역·이름 모드는 변경하지 않았다. 앞선 실행의 SS 번호 자동 선택과 디자이너의 어류 이름 그룹은 별개로 기록하며, 공용 효과 이관만으로 새 일반 시작의 실제 이름 표시가 확인됐다고 쓰지 않는다. 주·프로빈스·항구 참조와 지도도 변경하지 않았다.

### 예상 수량과 검증 범위

다음은 소스상 기존 함대에 50척을 더한 **기대값**이며 이번 후속의 새 UI 관측이 아니다.

| 시작 규칙 | 기존 전체 / 잠수함 | 수정 후 기대 전체 / 잠수함 |
|---|---:|---:|
| 일반, MTG·legacy | 21 / 5 | **71 / 55** |
| 중견국, MTG·legacy | 32 / 7 | **82 / 57** |
| 강대국, MTG | 114 / 45 | **164 / 95** |
| 강대국, legacy | 111 / 45 | **161 / 95** |

- **소스·조립 확인:** root가 `build_runtime.py --write`에서 **174 outputs, 12618 fragments, 1 regenerated**를 확인했다. 다시 `--check`한 결과는 **0 stale**이며, 재생성 경로는 `history/countries/KOR - Korea.txt` 하나다. 기록은 외부 후속 작업 폴더의 `runtime-assembly-write.txt`, `runtime-assembly-check.txt`에 있다. CRLF 조각의 실제 줄끝을 유지한 `git -c core.whitespace=cr-at-eol diff --check`도 통과했다.
- **분기·중복 지급 검사:** 독립 정적 검사 **82 PASS / 0 FAIL**을 확인했다(`static-scope-validation.json`). 일반·중견국·강대국 × MTG 유무의 6개 소스 경로가 각각 50척을 생성하며 위 기대 수량과 일치했다. 재호출·이미 지급됨·구버전 저장의 자격 표식 부재도 확인했다. 기존 helper008·036 효과와 함명 풀의 보존, 생성 국가 이력의 표식 외 바이트 보존도 대조했다. 검사기의 초기 가정 오류 3건(OOB 호출의 확장자 생략과 조각 끝 개행)을 수정한 이유와 최초 결과는 같은 JSON에 남겼다. 이 결과는 소스 평가이며 엔진 실행·화면 관측을 대신하지 않는다.
- **기존 실행 환경:** 읽기 전용 `system.log` 확인 결과, 사용자 기존 프로세스는 **1.20.1.0.0fd1 (31ab)**, DLC **38개**, 실제 활성 모드 **HOK + English Translation**으로 시작했다. `31ab`는 수정 전 사용자 프로세스의 체크섬이며 수정본의 체크섬이나 실행 검증 결과가 아니다. 외부 후속 작업 폴더의 `selected-mods-read-only.json`, `protected-user-game.json`에 환경 근거를 보존했다.
- **실행 미수행:** 사용자 소유 HOI4 프로세스 **PID 23872**, 시작 **21:38:26**을 보호한다. 이번 후속에서는 게임을 실행·종료·조작하거나 설정·플레이셋을 바꾸지 않았다. 따라서 새 일반·중견국 callback, 최종 강대국 공용 호출, legacy, 저장 재로드의 실제 실행은 아직 검증하지 않았다. 앞서 모듈 블록과 50척을 관측한 결과는 이관 전 강대국 경로의 증거이며 새 일반 callback을 입증하지 않는다.
- **적용 시점:** 수정된 startup과 국가 이력을 읽으려면 **HOI4를 완전히 종료·재시작하고 새 게임을 시작해야 한다.** 현재 실행 중인 게임이나 기존 저장에는 자동으로 50척이 추가되지 않는다.
- **다이어그램 의도적 유지:** 기존 개념도 D05·D13·D14의 startup→국가 효과, 물리 입력, 새 게임 이력과 저장의 구분은 유지된다. 새 구체적 호출은 위 표로 기록하고 도표 원본·미리보기·이미지·갤러리를 변경하거나 렌더하지 않았다.
- 이번 후속에서 커밋·푸시·업로드·외부 발행은 하지 않았다. 시험 자료를 저장소 안에 만들거나 사용자 저장을 수정하지 않았다.

<a id="deployment-20261204"></a>

## 20·20·10척 전대 배치 후속 · 2026-12-04

사용자는 추가 50척을 처음부터 배치하고 **20척·20척·10척**으로 나누도록 요청했다. 이번 변경은 기존 일반 시작 수정과 설계를 유지하면서 추가분의 초기 편성만 바꾼다. 기존 잠수함 5척과 중견국·강대국의 별도 증원은 보존한다. 이전 `create_ship`의 예비 함대 관측은 현재 배치 구현의 검증으로 재사용하지 않는다.

작업 소스는 같은 branch·HEAD와 앞선 미커밋 작업이다. 수정 전 사본과 helper·보고서·로그·화면 증거의 위치는 **`C:\hoi\test\korean-submarines-deployment-20261204\`**다. `source-before/`에 공용 효과·callback·이 문서의 이전 사본, `implementation-manifest.json`에 실제 변경·추가 경로와 함명 출처를 보존했다. 앞선 두 시험 폴더는 역사 자료로 유지한다.

### 변경과 영향 대장

| 기능·후보 | 기대 결과와 근거 | 처리 |
|---|---|---|
| `HOK_KOR_add_starting_submarines` | 설치본 `documentation/effects_documentation.html:2882`는 `create_ship`이 예비 함대로 보낸다고 명시한다. 기존 설계 등록 뒤 DLC별 고유 증원 OOB를 `load_oob`로 불러온다. | **수정** — 개별 생성 50회를 배치 OOB로 교체. 기술·모듈·eligible/granted·호출 scope와 순서는 보존. |
| [MTG 증원 OOB](../../history/units/HOK_KOR_starting_submarines_mtg.txt), [legacy 증원 OOB](../../history/units/HOK_KOR_starting_submarines_legacy.txt) | 바닐라와 기존 정상 해군 OOB의 `units → fleet → task_force → ship` 구조를 따른다. `Jamsuham Saryeongbu II` 함대 아래 `Je 5/6/7 Jamsu-Jeondae`를 각각 20/20/10척으로 지정한다. | **추가** — 기존 OOB와 다른 경로·함대명을 사용해 외부 이름 모드의 기존 OOB 덮어쓰기와 같은 이름 병합 추정을 피함. manifest에 없는 직접 정의이며 생성 출력이 아님. |
| 함명·표시 | 기존 `KOR_FISH`의 첫 50개, `Yeon-eo`부터 `Nu-chi`까지에 기존 `ROKS ` 접두사를 붙인다. `unique` 풀에 대한 검증되지 않은 `ordered_name` 적용 대신 명시 이름을 쓴다. | **수정** — 자동 SS 번호에서 승인된 기존 어류 이름 재사용으로 변경. 풀·현지화 키·외부 번역은 **의도적 유지**. 함대·전대명은 기존 로마자 표기 방식의 직접 문자열이며 별도 내부 키를 노출하지 않음. |
| 항구 프로빈스848 | [함경 주1028](../../history/states/1028%20-%20Hamgyong.txt)의 소속 프로빈스, 1936년 KOR 소유, 해군기지3. `map/definition.csv:849`에서 해안 육지이며 기존 잠수전대의 항구와 같다. | **추가 참조** — 함대의 `naval_base`와 세 전대의 `location`에 사용. 지도·소유·건물과 기존 항구 참조는 **의도적 유지**. 1939년 날짜별 일본 이관은 이번 1936년 범위에서 **제외**. |
| 일반·중견국 callback / 강대국 helper036 / 국가 이력002 | 앞선 공용 지급 호출·새 게임 자격·중복 방지를 그대로 사용한다. | **의도적 유지** — 이번 후속 시작 사본과 바이트가 같음. 기존 저장 소급 지급·편성 이관은 **제외**. |
| 활성 번역·기존 함대 | 현재 선택은 HOK + English Translation Anime Modder's Edition. 번역 사본의 `docs/interface/localisation`과 descriptor에 신규 OOB·공용 효과를 가리는 관련 경로·`replace_path`가 없다. | **의도적 유지** — 다른 저장소는 편집하지 않음. 기존 함대·설계와 어류 풀을 보존하며 새 50개 명시 이름과 기존 해군 OOB의 명시 이름은 중복되지 않음. |

이름 수·함대 수는 별개다. 새 함대 1개, 새 전대 3개, 새 잠수함 50척이며 일반 시작 기대 총량은 전체71척·잠수함55척이다. 중견국82/57, 강대국MTG164/95·legacy161/95 기대값은 앞선 공용 지급 수정과 같다. 항구에 편성된 상태로 시작하며 해역·통상파괴 임무는 자동 지정하지 않는다.

### 검증과 한계

- **소스:** 독립 검사 `static-deployment-validation.json` **80 PASS / 0 FAIL**. 두 OOB의 구조·20/20/10·50개 함명·설계 연결·항구, 6개 시작/DLC 경로, 재지급 차단과 구버전 저장 제외를 확인했다. 기존 callback·helper·국가 이력과 설계·기술의 보존도 대조했다.
- **조립·차이:** `runtime-assembly-check.txt`에서 **174 outputs / 12618 fragments / 0 stale**. `git -c core.whitespace=cr-at-eol diff --check` 통과. 이번 배치 후속은 조립 원본이나 생성 출력을 변경하지 않았다.
- **실제 새 게임·UI:** 완전 재시작한 **1.20.1.0.0fd1 (bb42)**, HOK + 영문 번역 2모드, 로그상 활성 DLC38개에서 1936년 대한민국의 국력 규칙 **기본**을 직접 확인하고 시작했다. 시험 PID18796은 22:09:11에 시작했으며 사용자의 이전 게임 프로세스는 이 작업 전에 이미 종료돼 있었다. 1936.01.01.12 일시정지 상태에서 기존21척과 추가50척, **전체71척·잠수함55척**, `Jamsuham Saryeongbu II`의 **50척 / 3전대 / 20·20·10척**, 원산 모항·함경남도 정박과 기존5척의 별도 전대를 관측했다. `normal-rule-default.png`, `normal-deployed50-20-20-10.png`, `normal-taskforce7-ten.png`에 근거를 보존했다. 강제 효과·콘솔 재로드를 사용하지 않았다.
- **실제 함명·선체:** `normal-fishnames-design.png`에서 제7전대의 `ROKS Baemjang-eo`, `Gomchi`, `Supsang-eo`, `Gaesang-eo`, `Hyungsang-eo`와 새 설계명을 확인했다. 화면의 **기초 잠수함**은 설치본 `localisation/korean/equip_naval_l_korean.yml:138`의 `ship_hull_submarine_2` 표시이며 legacy `submarine_2`는 같은 파일4행의 **잠수함 II**다. 활성 두 모드에 해당 기본 선체 키의 덮어쓰기는 확인되지 않아 모듈식 분기 실행을 강하게 뒷받침한다. `Man the Guns` 정의는 설치본 `integrated_dlc/dlc023_man_the_guns/dlc023.dlc`에 있으므로 활성 DLC 목록의 이름 부재를 미설치로 판정하지 않는다. 50개 이름 전수 UI 열람·모듈 재검사는 이번에 하지 않았으며 이전 동일 모듈 설계의 관측과 구분한다.
- **실행 로그:** `logs-final/`과 독립 검토 `runtime-log-review.json`에서 마지막 날짜1936.01.01.12, 새 잠수함 효과·OOB·설계·선체·모듈을 지목하는 오류 **0건**을 확인했다. 이전 오류17종은 유지됐고 설정 화면에서 `difficulty_setting_item/background` 경고9회가 새로 관측됐다. 활성 번역의 GUI 표시 경로에 대응하나 원인은 미확정이며 잠수함 오류로 귀속하거나 이번 범위에서 수리하지 않았다.
- **설정·저장 보존:** `settings-preservation.json`에서 `dlc_load.json`, `pdx_settings.txt`, `settings.txt` 3개가 실행 전 사본과 SHA-256 일치했다. 임시 설정·플레이셋 변경은 없었다. `save-preservation.json`에서 기존 저장 **208개**의 이름·크기·기록 정밀도의 수정 시각 변화가0개였다. 최초 비교는 직렬화된 날짜 문자열과 DateTime 객체를 섞어 허위 차이를 냈으므로 양쪽을 같은 형식으로 직렬화해 다시 대조했으며 최초 보고서도 외부 폴더에 보존했다. 전체 저장 내용 해시·새 저장 왕복·기존 저장 호환을 입증한 검사는 아니다. 새 저장은 만들지 않았다.
- **검증 한계:** 이번 엔진 관측은 위 일반 시작·모듈식 선체 구성의 초기 배치에 한정한다. 중견국·강대국·legacy의 새 배치는 소스 검증이며 별도 실행하지 않았다. 장기 통상파괴 효과·AI·멀티플레이·저장 재로드는 검증하지 않았다.
- **시험 종료·Steam 상태:** 시험 게임은 메뉴의 정상 종료로 닫았고 남은 HOI4·launcher 프로세스0개를 확인했다. 실행 전과 종료 후 Steam이 프로세스 부재에도 실행 중/중지 중 표시를 유지했으므로 정상 Stop을 시도했다. 다른 게임·대기 다운로드가 없고 네트워크·디스크0bps인 것을 확인한 뒤 두 시점 모두 Steam 메뉴의 정상 종료·재시작으로 정리했다. 강제 종료는 사용하지 않았다. 최종 라이브러리의 초록 **플레이** 버튼을 `screenshots/final-steam-play.png`에 보존했다. 설정 복원 덮어쓰기는 필요하지 않았으며 `runtime-outcome.json`에 최종 소스 해시와 관측 범위를 남겼다.
- **기존 시험 산출물:** `docs/assets/korean-fascist-mobilization-validation-20260923/`의 `hide-upper.png`, `normal-completion.png`, `normal-progress.png`, `show-upper.png` 총 **815,391바이트**는 이번에 확인한 기존 시험 그림이며 외부 이관·정리가 미결이다. 이번 편성 작업의 정리 범위가 아니므로 그대로 두었다. 새 시험 자료는 외부 작업 폴더에만 둔다.
- **다이어그램:** D05·D13·D14의 startup→국가 효과→초기 편성, 물리 입력과 새 게임/저장 구분 관계는 유지한다. 구체적 새 OOB 연결은 위 대장에 기록했고 도표·렌더 결과는 **의도적 유지**했다.
- 적용은 **완전 재시작 후 새 게임**부터다. 이미 생성된 예비 함대나 기존 저장은 이 초기화 변경으로 재편성되지 않는다. 커밋·푸시·업로드·발행은 수행하지 않았다.

<a id="reinforcement-100-20261209"></a>

## 100척·20척씩 5전대 증강 후속 · 2026-12-09

사용자는 설명만 하는 단계 이후 **20·20·20·20·20척으로 총 100척**을 구성하도록 코드 수정을 명시했다. 이번 변경은 호환성 수리가 아니라 승인된 시작 전력 증강이다. 작업 대상은 `C:\hoi\hearts_of_korea`, branch `feat/korean-focus-expansion-ai`, HEAD `c196e2478f3b87a9fba388e1de237ad531fbf468`이며 시작 작업 트리는 깨끗했다. 기존 함대에 더하는 증원분만 50척에서 100척으로 바꾸고 함선 성능·연구·모듈·통상파괴 임무·다른 함종은 유지한다.

### 소스·선택 구성과 증거 위치

- 저장소의 두 증원 OOB와 공용 effect는 `src/runtime_manifest.json`에 없는 직접 편집 소스다. 조립 조각·manifest·생성 출력 경로를 변경하지 않았다.
- 이날 읽은 설치본 `launcher-settings.json`은 **Operation Postern v1.20.1.0.0fd1 (724a)**다. 이는 설치 선언값이며 이번 수정본의 실행 체크섬이 아니다. descriptor의 `supported_version="1.19.*"`도 유지했다.
- 사용자 데이터는 `C:\Users\jaewo\OneDrive\문서\Paradox Interactive\Hearts of Iron IV\`다. 이날 읽은 `dlc_load.json` 선택은 `mod/hearts_of_korea_Road_to_56.mod` → `mod/ugc_2769576030.mod` → `mod/ugc_820260968.mod`다. 첫 pointer는 **별도 `C:/hoi/hearts_of_korea_Road_to_56`**을 가리킨다. 본 원본판 pointer `mod/hearts of korea.mod`는 본 저장소를 가리키지만 그 선택 목록에 없다. 따라서 현재 선택된 RT56 플레이셋에 이번 변경이 적용됐다고 주장하지 않는다. 별도 RT56·번역·Workshop 사본, launcher pointer, 플레이셋과 사용자 설정을 수정하지 않았다.
- 새 보존 사본·helper·확인 결과는 **`C:\hoi\test\korean-submarines-100-20261209\`**에 둔다. `source-before/`에는 두 OOB·공용 effect·이 문서의 수정 전 사본이 있고, `expand_starting_submarines.py`와 `implementation-manifest.json`에는 수정 절차·함명 출처·생산 파일 전후 해시가 있다. `independent_static_check.py`와 `independent-static-validation.json`은 독립 소스 검사, `runtime-assembly-check.txt`는 조립 확인 결과다. `record_change.py`는 이 후속을 기록한 도구다. 이전 2026-12-04의 세 증거 폴더와 문서 내 과거 매핑은 유지한다. 실제 편집 원본은 계속 저장소이며 외부 사본은 게임 입력이 아니다.

### 변경 영향 대장

| 기능·후보 | 예상 의미와 근거 | 처리·확인 |
|---|---|---|
| [MTG OOB](../../history/units/HOK_KOR_starting_submarines_mtg.txt), [legacy OOB](../../history/units/HOK_KOR_starting_submarines_legacy.txt) | 기존 `Jamsuham Saryeongbu II` 함대와 제5·6·7전대의 기존 50척을 보존한다. 제7전대를 10→20척으로 늘리고 제8·9전대를 각각 20척으로 추가한다. | **수정 / 소스 확인** — 양 분기 모두 1함대·5전대·각20척·총100척. 기존 50척의 설정·순서·소속은 보존. |
| 함명·전대명·현지화 | 기존 `common/units/names_ships/KOR_ship_names.txt`의 `KOR_FISH` 70개를 순서대로 재사용하고, 부족한 30개는 첫30개에 ` II`를 붙여 고유하게 만든다. 기존 `ROKS ` 접두사와 `Je 8/9 Jamsu-Jeondae` 로마자 직접 문자열을 사용한다. | **수정 / 소스 확인** — 기존 50개 함명 유지, 100개 고유. 기존 시작 해군 OOB·중견국 명시 함명과 충돌 없음. 새 현지화 키·이름 풀·언어 채널·번역 override는 **의도적 유지**. 실제 UI 표시는 **미확인**. |
| 항구 province848 | 새 두 전대의 `location`도 기존 함대의 `naval_base=848`과 같다. 현재 `history/states/1028 - Hamgyong.txt`의 소속·1936 KOR 소유·해군기지3, `map/definition.csv`의 해안 육지 속성을 다시 읽었다. | **수정 / 소스 확인** — 기존 모항을 참조하는 위치2개 추가. 모항 대상·기존 참조·지도·건물은 **의도적 유지**. 1939년 JAP 이관과 한국 주 분할은 이번 1936 편성 변경에서 **제외**. |
| 공용 effect와 일반·중견국·강대국 호출 | `HOK_KOR_add_starting_submarines`의 MTG/legacy 설계 등록·OOB 호출, `v1_eligible` AND NOT `v1_granted`, 지급 후 granted 순서를 보존한다. | **의도적 유지 / 소스 확인** — effect에는 새 수량 설명 주석만 추가. 일반 callback·강대국 helper036·국가 이력의 실제 동작은 변경 없음. 과거 `20261204` 기여 주석은 당시 50척 이력으로 보존하며 두 OOB와 effect의 `20261209` 주석이 현재 수량을 설명한다. |
| 기존 저장·기존 함대·아키텍처 | 기존 저장에 이미 지급한 50척을 재지급하거나 새 flag로 다시 초기화하지 않는다. 기존5/7/45척 및 다른 함종을 보존한다. D05·D13·D14의 startup→국가 effect→OOB, 물리 소스와 새 게임/저장 구분은 같다. | **의도적 유지** — 소급 지급·저장 이관·전투 AI·탐지/폭뢰 보정·다이어그램 변경·렌더는 **제외**. 기존 저장 재로드 실행은 **미확인**. |
| 현재 선택 RT56·외부 번역 | 현재 선택 RT56는 별도 저장소이며 원본판의 이번 변경을 자동으로 가져오지 않는다. 활성 원본판 번역 구성을 이번에 실행한 바 없다. | **제외 / 실행 미확인** — 외부 저장소 변경·선택 구성 변경·패키징·업로드를 하지 않는다. |

### 기대 수량과 검증

증원 함대 자체는 **잠수함100척**이다. 아래는 기존 시작 전력을 더한 소스 기대값이며 새 UI 관측이 아니다.

| 시작 규칙 | 기존 전체 / 잠수함 | 이번 증원 후 기대 전체 / 잠수함 |
|---|---:|---:|
| 일반, MTG·legacy | 21 / 5 | **121 / 105** |
| 중견국, MTG·legacy | 32 / 7 | **132 / 107** |
| 강대국, MTG | 114 / 45 | **214 / 145** |
| 강대국, legacy | 111 / 45 | **211 / 145** |

- 이번 수량·반복 편성 변경의 필수 소스 확인은 양 분기의 편성·수량, 기존 50척 보존, 함명·장비·모항 연결, 지급 경로·기존 저장 표식 보존 및 변경 범위로 정했다. 독립 검사 **63 PASS / 0 FAIL**을 확인했다. 일반·중견국·강대국 × MTG/legacy의 6개 소스 경로와 eligible/granted 조건을 확인한 결과이며 실제 엔진 실행을 대신하지 않는다.
- `py -3 -B tools/build_runtime.py --check`는 **174 outputs / 12618 fragments / 0 stale**였다. 재생성은 하지 않았다. `git diff --check`와 `git -c core.whitespace=cr-at-eol diff --check`도 통과했다. ASCII 생산 파일의 기존 CRLF·인코딩과 이전 기여 주석을 보존했다.
- **구현 반영·정적 확인 완료 / 실제 로드·UI·효과·저장 실행 미검증.** 현재 선택 플레이셋이 별도 RT56이므로 원본판 100척의 실행 결과로 사용할 수 없다. 이번에는 게임을 실행하거나 설정·플레이셋·저장을 변경하지 않았다. 과거 50척 UI·로그 결과는 당시 소스의 증거로만 유지한다. 100개 함명 UI 열람·새 게임 지급·기존 저장 재로드·전투 성과·장기 AI·DLC별 실행·멀티플레이는 새로 검증하지 않았다.
- **적용:** 원본판 HOK를 선택하고 게임을 완전히 재시작한 뒤 새 게임을 시작해야 한다. 이미 지급된 기존 저장에는 추가50척이 자동 지급되지 않는다.
- **기존 시험 산출물 정리 미결:** `docs/assets/korean-fascist-mobilization-validation-20260923/`의 `hide-upper.png`, `normal-completion.png`, `normal-progress.png`, `show-upper.png` 4개·**815,391바이트**가 남아 있음을 다시 읽기 확인했다. 이번 범위는 정리가 아니므로 그대로 두었고 새 시험 자료는 위 외부 작업 폴더에만 만들었다.
- 생산 파일3개와 이 기록만 수정했다. 커밋·푸시·패키징·업로드·외부 발행은 하지 않았다.


<a id="procurement-lore-20261209"></a>

## 독일 잠수함 장기 도입 서사 후속 · 2026-12-09

사용자는 기존 「해군의 상황」에 한일 해군경쟁과 독일 잠수함 구매 배경을 추가하도록 승인했고, 직후 **구체적인 척수를 쓰지 않고 대량·장기 도입으로 표현**하도록 지정했다. 원본판 HOK에서 해당 문구만 추가했다. 시작 소스는 같은 branch `feat/korean-focus-expansion-ai` / HEAD `c196e2478f3b87a9fba388e1de237ad531fbf468`와 앞선 100척 편성의 미커밋 변경4파일이며, 그 편성·함선 성능·지급 동작은 그대로 보존했다.

### 표시 경로와 변경 영향

| 대상·후보 | 처리와 근거 | 검증·남은 항목 |
|---|---|---|
| `kor_events.5.d` | **수정** — [공유 설명 원본](../../src/runtime/presentation/localisation/shared/korea_event/country_events/001.part)에 기존 함선 구매 단락 뒤·대공황 단락 앞으로 새 문단1개를 추가했다. 일본의 영국제 군함 도입 → 한국의 지난10년간 독일제 잠수함 대량·장기 도입과 기술 협력 → 최근 개장·표준화 → 정비·승조원·부품 유지비 부담을 서술한다. 신규 문단에는 구체적인 척수를 쓰지 않는다. | **소스 확인** — 추가 문단과 기여 주석만 제거하면 이전 본문과 바이트가 일치한다. 기존 Tiger 구매·비전1950 중단·재정 및 군기 쇠퇴 서사를 보존했다. |
| 본체 Korean·English 채널 | **수정** — 각 `header_and_provenance/000.part`의 locale header 바로 뒤에 동일한 `#20261209_kpopmodder:` 기여 주석을 추가했다. 공유 원본의 변경 키 바로 위에도 기여 주석을 남겼다. manifest대로 `localisation/korean/korea_event_l_korean.yml`과 `localisation/english/korea_event_l_english.yml`만 재조립했다. 두 채널의 기존 한국어 본문 계약을 유지한다. | **소스 확인** — UTF-8 BOM·헤더·기존 줄끝, 양 채널의 동일 본문, 변경 키1개와 기존 토큰·문구 보존을 확인했다. 생성 출력을 직접 편집하지 않았다. |
| 사건·중점·기존 게임플레이 | **의도적 유지** — `events/korea__007_kor_events_5.txt`의 설명 참조와 `KOR_daehanminguk_haegun` 중점의 완료 보상 호출을 유지했다. 해당 사건은 시작 자동 팝업이 아니라 「대한민국 해군」 중점 완료 후 표시되는 경로다. 제목·선택지·보상·국민정신·OOB·설계·지급 표식은 바꾸지 않았다. | **소스 확인** — 이전100척 OOB 두 개와 공용 지급 effect의 SHA-256은 이번 문구 작업 시작과 같다. 도표 D05·D13·D14와 표시 연결 관계가 같으므로 아키텍처 원본·이미지·갤러리도 **의도적 유지**했다. |
| 외부 실제 영문 번역·RT56 | **제외** — 별도 `C:/hoi/Hearts of Korea English Translation Anime Modder's Edition/localisation/english/korea_event_l_english.yml`에는 같은 키의 이전 영문 설명이 독립 정의돼 있음을 읽었다. 해당 번역 모드를 켠 영어 환경에는 기존 번역이 본체 변경을 가릴 수 있다. 별도 RT56 사본·번역 저장소는 이번 원본판 문구 추가 범위에서 수정하지 않았다. | **미반영 / 실행 미확인** — 외부 영문 번역 동기화는 남은 항목이다. 앞선 실제 선택 목록의 RT56 플레이셋을 본체 문구 검증 구성으로 사용하지 않았다. |
| 실제 사건 UI | **미확인** — 문구 변경의 필수 확인을 단일 키·기존 문구와 토큰·쌍의 본문·BOM·조립 일치로 정하고 완료했다. | 게임 실행·UI 길이와 잘림·번역 선택별 실제 표시는 새로 검증하지 않았다. 과거 사건이나50척 UI 증거를 이번 문구의 실행 증거로 쓰지 않는다. |

### 실제 확인과 보존 위치

- 외부 작업 폴더는 **`C:\hoi\test\korean-submarine-lore-20261209\`**다. `source-before/`는 공유 본문·두 header 조각·두 생성 출력·이 기록의 이번 작업 전 사본, `add_procurement_lore.py`는 문구 반영 helper, `implementation-manifest.json`은 문단·원본 전후 해시와 기존 게임플레이 파일의 보존 기준이다. `source-verification.json`은 단일 키·쌍 본문·BOM·기존 문구·게임플레이 해시의 확인 결과다. 앞선100척 증강의 외부 폴더와 자료는 그대로 유지한다.
- `runtime-assembly-write.txt`는 **174 outputs / 12618 fragments / 2 regenerated**(해당 두 채널 출력만), `runtime-assembly-check.txt`는 **0 stale**을 기록한다. `git -c core.whitespace=cr-at-eol diff --check`가 통과했고 별도 에이전트의 읽기 대조에서도 변경 키·수량 비명시·기존 서사·행동 코드 보존을 확인했다. `record_lore.py`는 이 후속 기록을 남긴 helper다. 새 시험·중간 파일은 저장소 안에 만들지 않았다.
- 상태는 **문구 반영·정적 확인 완료 / 실제 UI와 외부 영문 번역 미확인·미반영**이다. 게임·설정·플레이셋·저장·지도·Workshop 사본을 변경하지 않았고 커밋·푸시·업로드를 하지 않았다. 앞선 절에 기록한 기존 시험 PNG4개·815,391바이트의 정리 미결도 유지한다.

<a id="design-history-20261210"></a>

## 1936년형 시작 설계의 국가 이력 이관 · 2026-12-10

사용자는 생산 목록에서 `Type VII-K Class 1936 Batch-I`만 신규 설계처럼 위에 강조되는 이유를 검토한 뒤, 기술·설계를 기존 시작 함선과 같은 국가 이력으로 옮기도록 구현을 승인했다. 작업 기준은 `C:\hoi\hearts_of_korea`, branch `feat/korean-focus-expansion-ai`, HEAD `8847671d58b9f40c46fd43b2cdaa6147b306d3a2`다. 기존 전함·순양함에도 설계 정의는 있었으며, 차이는 설계 유무가 아니라 기존 국가 이력의 설계와 startup 효과에서 뒤늦게 생성한 증원 설계의 초기화 경로였다. 바닐라 생산 GUI에는 `naval_equipment_info_entry`의 `GFX_new_naval_equipment_glow`가 있으나, 강조·정렬을 결정하는 엔진 내부 상태를 소스 읽기만으로 재현한 것은 아니다.

### 현재 편집 원본과 이전 위치

| 대상 | 이전 위치·역할 | 현재 위치·역할 |
|---|---|---|
| MTG 어뢰 II 기술, legacy 기초 잠수함 기술 | [공용 증원 효과](../../common/scripted_effects/HOK_KOR_starting_submarines_effects.txt) 안의 `set_technology` | [국가 이력 조각006](../../src/runtime/core/history/countries/KOR%20-%20Korea/006_technology_and_doctrines.part)의 기존 DLC별 시작 기술 분기에 통합. 기술 해금 자체와 MTG 수상함 어뢰관 II의 기존 부수 해금은 유지한다. |
| `Type VII-K Class 1936` 설계 | 공용 효과의 MTG/legacy `create_equipment_variant` | [국가 이력 조각008](../../src/runtime/core/history/countries/KOR%20-%20Korea/008_starting_resources_and_state.part)의 시작 설계. MTG의 선체 II·어뢰관 II 두 모듈·엔진 II·`KOR_FISH`, legacy의 `submarine_2`·`KOR_SS_HISTORICAL`, 설계명·`parent_version`을 보존한다. 기존 `Type VII-K Class` 등 다른 설계도 유지한다. |
| 엔진용 국가 이력 | [게임용 KOR 국가 이력](../../history/countries/KOR%20-%20Korea.txt) | 동일한 출력 경로를 [기존 manifest](../../src/runtime_manifest.json)의 순서로 재조립한다. 조각006·008이 편집 원본이며 생성 출력을 직접 편집하지 않는다. |
| 100척 지급과 중복 방지 | 공용 효과의 기술·설계 등록 뒤 DLC별 OOB 로드 | 공용 효과에는 DLC별 `load_oob`, eligible/granted 검사와 지급 후 granted 기록을 남긴다. [MTG OOB](../../history/units/HOK_KOR_starting_submarines_mtg.txt)·[legacy OOB](../../history/units/HOK_KOR_starting_submarines_legacy.txt)의 100척·5전대·함명·모항과 일반·중견국·강대국 호출자는 유지한다. |

기술과 설계를 새 게임 history에서 먼저 등록하고 startup은 배치만 담당하게 하는 변경이다. 기존 저장의 기술·설계를 삭제하거나 새 설계로 교체하는 이관은 추가하지 않는다. `v1_eligible`·`v1_granted` ID와 기존 지급 이력을 유지하므로 이미 받은 100척 또는 과거 50척을 다시 지급하도록 바꾸지 않는다. 기존 저장의 실제 재로드·표시 결과는 별도 확인 대상이다.

### 증거 위치와 검증 경계

이번 소스 사본·조립·확인 자료는 **`C:\hoi\test\starting-submarine-history-20261210\`**에 있다. `before/`는 두 국가 이력 조각·공용 effect·생성 이력·두 OOB·두 호출자, 총8파일의 수정 전 사본이며 `baseline.json`은 당시 경로·크기·SHA-256·BOM·줄끝 기록이다. `verify_history_migration.py`와 `verification.json`은 이번 이관의 정적 확인 절차·결과, `build-check.txt`는 조립 일치, `diff-check.txt`는 공백 확인 결과다. 저장소가 편집 원본이고 외부 사본은 증거 자료이며 게임 입력이 아니다. 앞선 `korean-submarines-50-20261204`, `korean-submarines-normal-start-20261204`, `korean-submarines-100-20261209`, `korean-submarine-lore-20261209` 폴더와 당시 관측은 이동·수정하지 않는다.

- **의도적 유지:** D05는 중국·시민사회 등 대표 호출 경로, D13은 기록된 물리 실행 구성, D14는 국가 이력·런타임·저장 구분의 개념도다. 이번 잠수함의 세부 등록 위치는 해당 그림의 노드·선을 바꾸지 않으므로 다이어그램·이미지·갤러리와 다크 설정을 유지하고 이 기록에서 현재 경로를 연결한다.
- **제외:** 수량·모듈·함명·항구·기존 전력·AI·밸런스·서사·현지화·외부 번역·RT56·Workshop 사본·descriptor·플레이셋 변경, 기존 시험 PNG4개 정리. 기존 기록의 수량·성능·UI 결과를 이번 초기화 이관의 통과로 옮기지 않는다.
- **기존 시험 산출물 정리 미결:** `docs/assets/korean-fascist-mobilization-validation-20260923/`의 PNG4개·**815,391바이트**가 남아 있음을 최종 읽기 확인했다. 이번 범위에서 이동·삭제하지 않았다.
- **소스·정적 확인 완료:** `verification.json`은 **49항목 통과**다. 중괄호·따옴표, 기존 설계11개와 이관한 DLC별 설계2개의 토큰 보존·단일 등록, 기술 등록의 선행, 공용 effect의 배치·DLC·일회 지급 조건·표식 순서 보존을 확인했다. 두 OOB는 수정 전 사본과 바이트가 같고, 양쪽 모두 20척씩5전대·100척의 설계 참조를 유지한다. 일반·중견국 startup과 강대국 호출자도 바이트가 같다. 생산 원본·출력의 BOM·CRLF를 보존했고 생성 출력은 `history/countries/KOR - Korea.txt` 하나만 갱신했다. 조립 확인은 **174 outputs / 12618 fragments / 0 stale**다.
- **공백 확인:** 저장소의 `.part`는 `-text`이므로 기본 `git diff --check`가 기존 CRLF를 새 행의 공백으로 잡은 초기 결과는 `diff-check-default-crlf.txt`에 구분해 남겼다. 소스 줄끝을 바꾸지 않고 명령 단위 `core.whitespace=blank-at-eol,blank-at-eof,space-before-tab,cr-at-eol`로 확인한 `diff-check.txt`는 통과했다.
- **실제 로드·UI·효과·저장 미검증:** 수정 전부터 사용자가 실행 중인 HOI4 PID1456은 그대로 유지했으며 게임을 재시작하거나 설정·저장을 변경하지 않았다. 그 실행의 로그에 기록된 **1.20.1.0.0fd1 (fd0a)**·HOK와 외부 English Translation 구성은 수정 전 관측이다. 신규 설계 강조 해제와100척 지급을 이번 변경으로 확인한 결과가 아니다. 변경 적용에는 완전 재시작 후 새 게임이 필요하며, DLC별 시작·기존 저장 재로드·장기 진행·멀티플레이도 이번에 실행하지 않았다. 커밋·푸시·패키징·업로드는 하지 않았다.
