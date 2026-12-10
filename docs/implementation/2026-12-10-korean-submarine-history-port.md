# 2026-12-10 시작 잠수함 기술·설계의 국가 이력 이관

상태: **구현 반영·범위별 정적 확인 완료 / 전체 정적88오류 유지 / RT56 실제 게임 검증 대기**. 전체 validator는 **24 PASS / 0 WARNING / 88 ERROR, exit1**이며 전체 통과가 아니다. 잠수함 기술·설계의 초기화 위치, 공용 지급 효과, 관련 편집 조각·생성 담당을 검토·수정·재생성·검증하기 전에 이 기록, [선택 입력](../upstream/hok-submarine-history-20261210/README.md), [편집 안내](../HOK_RUNTIME_SOURCE_LAYOUT.md)와 [변경 영향 절차](../HOK_CHANGE_COVERAGE_REVIEW.md)를 읽는다. 앞선 [100척 이식](2026-12-09-korean-submarine-reinforcement-port.md)·[해군 서사](2026-12-09-korean-submarine-lore-port.md)와 원본의 실행 기록은 각각 당시 소스의 이력이다.

## 범위와 기준

사용자는 원본의 12월10일 미커밋 업데이트를 읽기 검토한 뒤 반영을 승인했다. `Type VII-K Class 1936`이 생산 목록에서 신규 설계처럼 강조되는 문제에 대응하려는 원본의 초기화 경로 변경을 선택 이식한다. 기술·설계를 국가 이력에서 등록하고 startup은 배치만 담당하게 한다. 소스에서 확인할 수 있는 등록 위치와 엔진이 실제로 표시하는 강조·정렬 상태를 구분한다.

| 기준·위치 | 이번 관측과 역할 |
|---|---|
| 호환판 | `C:\hoi\hearts_of_korea_Road_to_56`, `feat/korean-focus-update-20260922@7fa81157557e9954469a221c7f9afe1e6945ffcf`; 시작 작업 트리 clean |
| HOK 원본 | 읽기 전용 `C:\hoi\hearts_of_korea`, `feat/korean-focus-expansion-ai@8847671d58b9f40c46fd43b2cdaa6147b306d3a2`와 미커밋5파일. 새 변경은 해당 HEAD에 포함되지 않음 |
| 실제 변경 단위 | 편집 조각2개·공용 effect1개·생성 국가 이력1개·원본 문서1개. 다섯 개의 독립 기능이 아님 |
| RT56 | Workshop `820260968`, manifest `8476489809038358872`. 관련 입력·전체 fingerprint와 확인 시점은 외부 기준선 자료를 따름 |
| 설치 선언·descriptor | 설치 `Operation Postern v1.20.1.0.0fd1 (724a)`는 launcher 선언값이며 이번 실행 checksum이 아님. 호환판의 기존 `1.19.*`, RT56/Korean Language/RT56 Korean Translation 의존성과 item `3796816200`은 유지 |
| 읽은 사용자 선택 | OneDrive HOI4 사용자 데이터의 원본 HOK+원본용 English Translation, `disabled_dlcs=[]`, 설정 언어 `l_korean`. RT56 검증 플레이셋이 아니며 이번에 설정을 바꾸지 않음 |
| 유지 입력 | `docs/upstream/hok-submarine-history-20261210/`, `tools/hok_submarine_history_lock.json`. 실제 목록·크기·SHA-256과 source/선조 역할은 manifest와 lock에서 구분 |
| 후속 소유 도구 | `tools/upstream_submarine_history.py`. lore 다음에 연결하는 정확한 두 출력·두 조각의 후속이며 이전39lock과 조립 manifest baseline은 보존 |
| 외부 작업 자료 | `C:\hoi\test\hok-rt56-submarine-history-20261210-01\`. 기준 사본·helper·검사 보고서의 위치이며 게임 입력이나 활성 source cache가 아님 |

외부 `baseline.json`은 Git 상태와 선택 입력/출력·조각의 크기·SHA-256·BOM·줄끝, `repository-before.json`은 작업 전 파일 목록을 보존한다. `environment-before.json`은 설치·descriptor·물리 pointer·선택 구성과 관련 원본/호스트 정의의 관측, `host-fingerprint-before.json`은 읽은 RT56 입력의 지문이다. `compat_before/`·`donor_before/`는 수정 전 증거 사본이며 저장소의 실제 편집 원본과 구분한다. 과거 cache와 이전 증거 폴더는 이동하거나 덮어쓰지 않는다.

## 변경과 편집 소유권

| 대상 | 이전 위치·역할 | 현재 위치·역할 |
|---|---|---|
| MTG 어뢰II·legacy 기초 잠수함 기술 | 공용 effect의 DLC별 `set_technology`, `popup=no` | `src/runtime/core/history/countries/KOR - Korea/006_technology_and_doctrines.part`의 기존 DLC별 시작 기술. 해당 기술과 MTG 수상함 어뢰관II의 기존 부수 해금은 유지 |
| MTG·legacy `Type VII-K Class 1936` | 같은 effect의 `create_equipment_variant` | `src/runtime/core/history/countries/KOR - Korea/008_starting_resources_and_state.part`의 시작 설계. MTG 선체II·어뢰관II 두 모듈·엔진II·`KOR_FISH`, legacy `submarine_2`·`KOR_SS_HISTORICAL`, 설계명·`parent_version` 유지 |
| 국가 이력 | 공통 조립 출력 `history/countries/KOR - Korea.txt` | 같은 출력 경로·기존 manifest 순서. 조각006·008만 편집하고 조립하며 생성 출력을 독립 편집하지 않음 |
| 공용 `HOK_KOR_add_starting_submarines` | 기술·설계 등록→DLC별 OOB→granted | eligible AND NOT granted→DLC별 OOB→granted. 기술·설계 생성은 제거하고 기존 포트·원본 기여 주석을 보존 |
| 생성·원장 후속 | December·100척·lore의 고정 계약 | 새 history 계층에서 알려진 선조/최종 바이트만 확인·변환하고 국가 이력·effect의 원장2행만 후속 출처로 연결. 과거 입력·기준 해시는 그대로 유지 |

국가 이력의 기존 `OVERRIDE`, 한국 전용 effect의 `ADD` 분류를 유지하면서 현재 RT56 통합본에 필요한 delta만 더한다. 원본 국가 이력 전체를 복사하지 않는다. 기존11설계, RT56 doctrine·수송기 보정, 한국 지도/분할 대응과 나머지 시작 이력은 보존한다. 수정한 조각의 근처에는 원본의 `#20261210_kpopmodder:` 의도 주석을 유지한다.

다시 확인하거나 승인된 후속 변경에 적용할 때의 입구는 다음과 같다. 이 안내 자체가 새 테스트·실행·수정 승인을 대신하지 않는다. 실제 조립·독립 소스 확인에는 기존 Python3.12, 후속 계약·전체 검사에는 기존 Python3.14의 절대 경로를 `-B`로 사용했다. 새 인터프리터·라이브러리를 설치하거나 저장소 bytecode를 만들지 않는다.

| 명령 | 범위 |
|---|---|
| `python -B tools/upstream_submarine_history.py --check` | 고정 선택 입력·조각2개·실제2출력과 보존한 OOB/호출자 확인 |
| `python -B tools/upstream_submarine_history.py --apply-sources` | 네 경로의 선조/최종 바이트 전체 사전 확인 뒤 필요한 조각·effect만 변경. 국가 이력 출력은 직접 쓰지 않음 |
| `python -B tools/build_runtime.py --write` → `--check` | 기존 manifest로 국가 이력을 조립하고 모든 등록 출력의 일치 확인 |
| `python -B tools/upstream_submarine_history.py --ledger-apply` → `--ledger-check` | 국가 이력·effect 두 행만 후속 출처/해시로 연결하고 확인 |

## 영향 범위와 처리

| 기능·분기 | 처리 | 기대 의미·근거와 남은 확인 |
|---|---|---|
| MTG 기술→1936설계→증원 OOB | **changed** | 기술·설계를 국가 이력에 먼저 둔다. 동일 기술·모듈·설계 토큰이며 startup의 실제 엔진 실행 순서와 UI 강조는 별도 확인 |
| legacy 기술→1936설계→증원 OOB | **changed** | `basic_submarine`과 기존 legacy 설계를 이력으로 옮긴다. DLC 대체 분기와 OOB 참조 유지 |
| 일반·중견국×MTG/legacy | **intentionally retained** | 기존 NOT 강대국 startup callback의 KOR scope에서 같은 공용 effect를 호출. 일반/중견국 기존 해군을 대체하지 않음 |
| 강대국×MTG/legacy | **intentionally retained** | 포트의 기존 `gookppong_on_actions.txt`에서 해군 OOB 로드 직후 같은 effect 호출. donor helper036 전체를 복사하지 않음 |
| eligible/granted·반복 호출·기존 저장 | **intentionally retained / unresolved** | 기존 flag ID와 지급 후 granted 순서 유지. 이미50/100척을 받은 저장에 재지급·새 flag·소급 기술/설계 이관을 추가하지 않음. 기존 저장 재로드는 실행 미확인 |
| 100척·5전대·함명·성능·모항 | **intentionally retained** | 두 OOB와 호출자를 보존. 이번 변경은 기존 함선 수량·모듈·위치를 바꾸지 않으며 지리 재이관을 하지 않음 |
| RT56 공유 기술·장비·모듈·이름 | **intentionally retained** | 기존 ID를 참조하며 공유 정의를 복사·수정하지 않음. 관련 호스트/바닐라 schema 근거와 실제 DLC 실행을 구분 |
| 한영 서사·현지화·외부 번역·그림 | **excluded** | 이번 원본 delta에 없음. 새 공개 flag/변수 표시 경로도 없으며 앞선 lore와 실제 영어를 유지 |
| 지도·1939·저장 마이그레이션·AI·밸런스 | **excluded** | 이번 초기화 이관의 범위 밖. 과거 실행을 새 검증으로 사용하지 않음 |
| 생산 UI의 신규 설계 강조·실제 지급·저장 | **unresolved** | 초기화 위치는 소스 확인 대상이며 강조 해제·실제100척·DLC별 실행·저장 보존은 재시작 후 게임 관측이 필요 |

## 실제 확인과 검증 경계

이번 필수 정적 범위는 단일 등록·기술 선행·설계/모듈 토큰·기존11설계와 나머지 이력 보존, 양 DLC와 세 시작 설정의 호출/guard·100척 OOB 보존, source/출력 조립 일치, 정확한 후속·역변환·원장·알 수 없는 입력 거부, 이전39lock·manifest baseline·원본/호스트/외부 설정 보존과 현재 전체 validator 결과의 이전 날짜 기록 대조다. 소스·정적 결과를 엔진 성공으로 표시하지 않는다.

| 확인 단계 | 실제 결과·상태 |
|---|---|
| 소스 반영·조립 | 조각006·008과 effect를 변경한 뒤 공통 assembler 사전 확인에서 국가 이력만 stale이었다. **227 outputs / 12,609 fragments / 1 regenerated**. 다른 출력은 쓰지 않음 |
| diff·줄끝 | 위4경로의 CRLF-aware scoped diff check 통과. 생성 출력은 assembler에서만 갱신 |
| 독립 소스 검사 | `independent-source-validation.json`: **93 PASS / 0 FAIL**. 기술·설계 이관, 기존11설계와 나머지 이력, 두 DLC·세 시작 설정의 호출/guard와100척 OOB 보존 확인. 원본의49항목 통과는 합산하지 않음 |
| 후속 raw/parts·역변환·원장 계약 | `successor-contracts.json`: **65 PASS / 0 FAIL**, CLI10명령 통과. 새 history·lore·100척·December의 check/ledger-check, `build_runtime.py --check`의 **227 outputs / 12,609 fragments / 0 stale**, manifest `--refactor-only` 무변경을 확인 |
| 외부 원본·호스트·설정 보존 | `external-preservation-review.json`: RT56 **28,862파일의 추가·삭제·변경0**, 기록된 설정·schema·registry 입력과 선택 donor9파일 불일치0. 읽은 물리 입력의 보존 결과이며 전체 호스트 동작의 실행 증거가 아님 |
| 전체 정적 결과·이전 날짜 대조 | `validation-after.log`: **24 PASS / 0 WARNING / 88 ERROR, exit1**(113.6초).12월9일 lore의 **22 PASS / 기존88 ERROR**와 대조했으며 이번 수정 직전에 동결해 재실행한 기준선은 아님. signature 비교는 같은88개·신규0·제거0; 전체 통과가 아님 |
| 최종 범위·출처·기존 자료 | `final-review.json` 통과. 실제 엔진 파일은 국가 이력·effect2개만 변경, 기대한 편집 조각2개 외 예상하지 않은 추가·변경·삭제0. 소스 인덱스2파일 행·1기능의 후속 소유권과 위치를 갱신하고 기존 baseline·count를 보존. 선택 donor9파일·Git HEAD `7fa81157`·기존 bytecode21파일/1,088,888바이트 보존과 새 문서 링크 유효성을 확인 |
| C0/C1 로드·UI·실제 효과·저장 | **미실행**. `process-observation.json`에서 HOI4 실행 프로세스가 없음을 확인했다. 이번 작업에서 게임을 새로 실행하거나 설정·선택·저장을 변경하지 않음 |

독립 소스 확인의 최초 **91 PASS / 0 FAIL** 보고는 강대국 규칙의 placeholder 가정을 포함했다. 실제 등록된 option에 맞춰 검사 조건을 고치고2항목을 추가해 최종93항목으로 다시 확인했다. 최초 helper·결과·로그는 외부 `history/independent_source_check-first.py`, `history/independent-source-validation-first.json`, `history/independent-source-check-first.log`에 보존한다. 생산 코드를 바꿔 검사 가정을 통과시키지 않았고 최초 수치를 최종 결과로 표시하지 않는다.

환경 조회의 첫 실행은 JSON 기준선 생성 뒤 cp949 콘솔 출력에서 실패했다. `environment-first-result.json`에 해당 도구 결과를 구분해 보존하며, 이미 생성된 `environment-before.json`과 후속 읽기 확인을 사용했다. 이 콘솔 출력 실패를 게임 소스나 환경 기준선의 누락으로 해석하지 않는다.

전체 validator의 원시 비교 `validation-comparison.json`에는 추가7·제거7문구가 남는다. 모두 Python3.12와3.14의 traceback 호출·caret 표시 차이이며 이를 원시 문구 동일로 기록하지 않는다. `validation-signature-comparison.json`은 직접 ERROR행을 그대로 비교하고, 하위 프로세스 traceback에 한해서 검사명·종료코드·최종 `ValueError`를 비교해 기존과 같은88개 signature를 확인했다. 현재 source/input drift와 상속된 중복 현지화 등 기존88오류는 해결하지 않았으며 이번 초기화 이관의 범위 밖 미결이다. 새 후속 검사2개 PASS가 전체 validator 실패나 실제 게임 검증을 대체하지 않는다.

변경이 실제로 적용되는 새 게임에는 완전 재시작이 필요하다. 신규 설계 강조 해제, 일반/중견국/강대국×MTG/legacy 실제 지급, 변경 전 저장 재로드와 장기 진행·AI·멀티플레이는 새 관측 전 보장하지 않는다. 이번 소스 이관을 전체 RT56 리베이스나 설치1.20 전체 호환 판정으로 확대하지 않는다.

## 구조 문서와 기존 자료

D05는 대표 호출 경로, D13은 물리 소스·runtime 구성, D14/D21은 history 초기화·runtime callback·저장 복원 구분을 설명한다. 기술·설계를 기존 history 노드로 옮기며 callback→공용 effect→DLC OOB·중복 guard는 유지하므로 해당 Mermaid의 노드·선을 바꾸지 않는다. D08/D20/D22도 선택 입력·정확한 후속 소유자·역변환·원장이라는 기존 관계를 유지하고 구체 두 출력의 담당만 추가한다. **38개 다이어그램 정본·항상 다크 PNG/SVG·갤러리·manifest를 의도적 유지**하며 렌더하지 않는다. 최신 구체 위치는 [콘텐츠](../architecture/content-flow.md), [수명주기](../architecture/load-and-lifecycle.md), [생성](../architecture/source-and-generation.md) 설명에 연결한다.

기존 호환판 `tools/__pycache__/`의21파일·1,088,888바이트와 원본 `docs/assets/korean-fascist-mobilization-validation-20260923/`의 시험 PNG4개·815,391바이트는 정리 미결로 보존한다. 새 시험·중간 자료는 위 외부 작업 폴더에만 둔다. 원본·Workshop·게임 설치·사용자 설정을 변경하지 않으며 Git 커밋·푸시·정리·패키징·업로드·발행은 이번 범위가 아니다.
