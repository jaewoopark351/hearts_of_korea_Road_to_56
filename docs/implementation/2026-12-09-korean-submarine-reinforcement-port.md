# 2026-12-09 시작 잠수함 100척 증원 이식

상태: **소스 구현·정적 범위 확인 / RT56 실제 게임 검증 대기**. 전체 정적 검사는 **20 PASS / 0 WARNING / 기존과 동일한88 ERROR**로 전체 통과가 아니다. 시작 잠수함의 수량·함명·모항·지급 경로 또는 생성 담당을 검토·수정·재생성·검증하기 전에 이 기록, [선택 입력](../upstream/hok-submarines-100-20261209/README.md), [편집 안내](../HOK_RUNTIME_SOURCE_LAYOUT.md), [변경 영향 절차](../HOK_CHANGE_COVERAGE_REVIEW.md)를 읽는다. 12월5일의 [50척 이식](2026-12-05-hok-december-update-port.md)과 원본의 실행 기록은 각각 당시 소스의 이력이다.

## 범위와 기준

사용자가 원본 업데이트 확인 뒤 반영 구현을 승인했다. 원본의 1936년형 잠수함 증원분을 50척에서 **100척, 20척씩 5전대**로 바꾸는 선택 이식이다. 기존 함대에 더하는 수량의 변경이며 호환성 수리나 함선 성능 조정으로 분류하지 않는다. 생산 변경은 MTG/legacy 증원 OOB 두 파일과 공용 effect의 새 설명 주석으로 한정한다. 원본 HOK·RT56·게임 설치·사용자 설정은 읽기 전용이며 게임 실행·설정 변경·커밋·푸시·배포는 이번 작업에 포함하지 않는다.

| 기준 | 이번 관측·역할 |
|---|---|
| 호환판 | `C:\hoi\hearts_of_korea_Road_to_56`, `feat/korean-focus-update-20260922@73a3c4386757a9802686a703bf52fbdd979bb2d8` |
| HOK 원본 | `C:\hoi\hearts_of_korea`, `feat/korean-focus-expansion-ai@c196e2478f3b87a9fba388e1de237ad531fbf468`와 12월9일 미커밋4파일. HEAD만으로 이번 변경을 식별하지 않음 |
| RT56 현재 관측 | Workshop `820260968`, manifest **`8476489809038358872`**. 12월5일 기록의 `5733458096425594575`와 다름 |
| 설치 선언·descriptor | `launcher-settings.json`: `Operation Postern v1.20.1.0.0fd1 (724a)`. 실제 실행 checksum이 아님. RT56는 `1.20.*`, 호환판은 기존 `1.19.*`·RT56/Korean Language/RT56 Korean Translation 의존성·호환 item `3796816200` 유지 |
| 실제 사용자 데이터·선택 | `C:\Users\jaewo\OneDrive\문서\Paradox Interactive\Hearts of Iron IV\` 존재. `dlc_load.json`의 원본 HOK+원본 영어2개·`disabled_dlcs=[]`를 읽기 확인했으며 RT56 시험 구성이 아님. 실제 게임 언어·활성 DLC수·최종 유효 정의는 이번 엔진 실행으로 확인하지 않음 |
| 호스트 경계 | 과거 source pin·lock·선조는 유지. 이번 세 출력과 관련한 현재 장비·경로/ID 충돌·모항을 확인하며 RT56 전체 리베이스는 제외 |
| 새 유지 입력 | `docs/upstream/hok-submarines-100-20261209/`, `tools/hok_submarine_update_lock.json`. 원본·호환판 전후 바이트와 출처는 별도 역할로 보존 |
| 새 소유 도구 | `tools/upstream_submarine_update.py`. 기존 December 계층 이후의 세 출력만 소유 |
| 외부 작업 자료 | `C:\hoi\test\hok-rt56-submarines-100-20261209-01\`. helper·기준 사본·보고서는 이곳에 두며 활성 source cache를 대체하지 않음 |

현재 manifest가 달라졌다는 사실을 이전의 전체 호스트 검증 성공으로 해석하지 않는다. 설치 선언값·물리 선택·DLC·실제 실행 checksum과 이번 정적 비교는 구분하며 RT56의 전체 지도·세계/공유 시스템 호환을 새로 보장하지 않는다. 최초 비승격 shell 조회에서 사용자 데이터를 찾지 못한 관측은 이후 독립 Python 기준선의 실제 OneDrive 경로 확인과 구분한다. `baseline.json`의 `settings_observations`·`descriptors`가 이번 물리 경로·해시 관측의 기준이며 `dlc_load.json`·`settings.txt`·launcher/descriptor를 읽은 사실은 실제 게임 실행 증거가 아니다.

## 동작과 편집 소유권

증원 함대 `Jamsuham Saryeongbu II`와 기존50척의 설정·순서·소속을 보존한다. 제7전대를10→20척으로 늘리고 제8·9전대를 각각20척 추가한다. MTG는 `ship_hull_submarine_2`, legacy는 `submarine_2`, 양쪽의 설계명은 `Type VII-K Class 1936`을 유지한다. 기존 장비·기술·모듈·설계 생성 순서·통상파괴 임무의 미지정 상태는 바꾸지 않는다. 기존 MTG 어뢰II 해금이 수상 어뢰관II도 여는 부수 효과는 선행 이식의 동작으로 유지한다.

| 게임 출력·기존 분류 | 현재 편집/생성 계약 |
|---|---|
| `history/units/HOK_KOR_starting_submarines_mtg.txt` · ADD | 신규100척 편성. 공통 runtime manifest 밖의 직접 정의이며 새 후속 lock이 정확한 선조/최종 바이트를 관리 |
| `history/units/HOK_KOR_starting_submarines_legacy.txt` · ADD | MTG와 같은5전대·함명·위치, legacy 장비 참조 보존 |
| `common/scripted_effects/HOK_KOR_starting_submarines_effects.txt` · ADD | 원본의12월9일 수량 설명과 포트 기여 주석. 기존 실제 effect token·guard·장비·OOB 호출은 유지 |

세 출력은 [December 선행 입력](../upstream/hok-december-update-20261205/README.md)의 고정 사본을 수정해 대신하지 않는다. 새 계층이 확인한 정확한 후속 바이트만 과거 비교용으로 역변환한다. 과거 raw 계약을 없애거나 일반 파일 읽기·`Path`를 과거 바이트로 치환하지 않는다. 통합 원장도 세 경로의 최종 해시·후속 출처만 갱신하며 무관한 행과 기존 provenance를 보존한다. 조립 manifest의 baseline, 기존 소스 캐시, 이전 capsule은 유지한다.

새 capsule의 `donor/`에는 선택 원본3runtime와 원본 사건 기록1개, `compat_before/`에는 이전 포트3runtime와 기존 전체 원장을 둔다. `source-manifest.json`과 새 lock이 경로·크기·해시·원본 미커밋 상태를 연결한다. 이전37lock과 과거 capsule의 바이트는 보존한다. 조립 manifest·조각 변경은 없다. 현재 말단 `english_manchurian_alignment.py`의 경로별 finalize/historical 및 원장 후속에서 새 소유자에게 세 경로만 위임하며 December 자체의50척 역사 검사는 그대로 유지한다.

다음은 이 계층을 다시 확인하거나 승인된 수정에 적용할 때의 명시된 입구다. 이 문서의 명령 안내가 새 실행·수정 승인을 대신하지 않는다.

| 명령 | 범위 |
|---|---|
| `python -B tools/upstream_submarine_update.py --check` | 선택 입력·최종3출력·소유 계약 확인 |
| `python -B tools/upstream_submarine_update.py --apply` | 사전3파일 전체 정합 확인 뒤 허용된3runtime만 적용. 알 수 없는 현재 변경은 거부 |
| `python -B tools/upstream_submarine_update.py --ledger-check` | 세 출력의 최종 원장·후속 출처 확인 |
| `python -B tools/upstream_submarine_update.py --ledger-apply` | 기존 원장3행만 후속 해시·출처 갱신 |

## 변경 영향·표시·지리 대장

소스 검토에는 [주 참조 스킬](../skills/hok-rt56-state-reference-review/SKILL.md), [현지화 스킬](../skills/hok-rt56-localisation-review/SKILL.md), [ADR-0002](../decisions/0002-map-id-migration.md), [ADR-0006](../decisions/0006-korean-state-split-integration.md)과 [한국15주 대응](../data/HOK_KOREAN_STATE_SPLIT_PORT_MAPPING.json), [언어 계약](../decisions/0003-localisation-contract.md), [HOK/RT56 소유권](../decisions/0004-hok-korean-content-priority.md)을 적용한다.

| 기능·호출부·분기 | 처리 | 기대 의미·현재 근거·남은 확인 |
|---|---|---|
| MTG/legacy OOB의 제5~9전대 | **changed** | 각각20척·총100척. 기존 제5·6전대와 제7전대의 앞10척 보존. 두 장비 경로를 구분하며 엔진 생성 수량은 별도 미검증 |
| 공용 `HOK_KOR_add_starting_submarines` | **changed / intentionally retained** | 새 수량 설명만 추가. `eligible AND NOT granted` → 설계 생성 → DLC별 OOB → granted 설정의 실제 순서는 유지 |
| 일반×MTG·일반×legacy | **intentionally retained** | `HOK_KOR_starting_navy_on_actions.txt`가 `GOOKPPONG_ENABLED`가 아닌 시작에서 KOR scope의 공용 효과를 호출 |
| 중견국×MTG·중견국×legacy | **intentionally retained** | 같은 NOT 강대국 callback. 기존 중견국 전력을 교체하지 않고 공용 증원만 추가 |
| 강대국×MTG·강대국×legacy | **intentionally retained** | 포트 `gookppong_on_actions.txt`의 기존 DLC 해군 OOB 직후 공용 효과 호출. 원본 helper036 전체를 복사하지 않음 |
| 새 이력·반복 호출·기존 저장 | **intentionally retained** | `history/countries/KOR - Korea.txt`와 호환판 편집 조각의 기존 eligible 유지. granted가 있거나 eligible이 없는 경우 미지급. 이미50척을 받은 저장에 추가50척 소급 지급·새 flag·마이그레이션 없음 |
| 모항/전대 `province848` | **intentionally retained** | 현행 `map/definition.csv`의 land/coastal, `history/states/918-Hamgyong.txt`의 province 소속·1936 KOR 소유·해군기지3을 읽기 대조. donor state1028→포트918 대응과 province848을 구분. 새 전대2개의 위치도 같은 항구이며 지도·기지·기존 전대 위치는 유지 |
| 함명100개·함대/전대 표시 | **changed / intentionally retained** | 기존 `KOR_FISH`의70개를 순서대로 재사용하고 첫30개에 ` II`를 붙임. 기존 `ROKS `·로마자 직접 이름과 앞50개 함명 유지. 제8·9전대 직접 문자열 추가. 새 이름 pool·현지화 키·locale 파일·번역 override는 추가하지 않음. 실제 UI·외부 이름 모드 우선순위는 미검증 |
| 내부 eligible/granted flag | **intentionally retained** | startup·국가 이력·공용 helper 안의 지급 제어이며 이번 변경으로 공개 tooltip 경로를 만들지 않음. 저장 ID 번역·개명 없음 |
| RT56 장비·기술·모듈·이름 공유 정의 | **intentionally retained** | 기존 ID를 참조하며 공유 정의 복사·재설계 없음. 현재 호스트에서의 참조 확인과 실제 DLC 실행은 구분 |
| 일반판 영어 서브모드·활성 외부 번역 | **excluded / unresolved** | 호환판 자체 한영 계약 유지. 새 locale 키가 없는 직접 함명 변경이며 외부 번역·설정은 수정하지 않음. 실제 선택 정의·렌더·함명 모드 영향은 UI 확인 전 미확인 |
| 병기창·병무청·타 중점/국가·지도·1939 | **excluded** | 이번 원본 delta에 없음. 기존15주·날짜별JAP 이력·호스트 bookmark를 보존. 과거 실행을 새100척 증거로 쓰지 않음 |
| C0/C1 로드·지급·UI·저장·전투 | **unresolved** | 실제 게임 실행 없음. 동등 소스6분기 확인을 실제6개 실행·정상 진행·구저장 호환으로 확대하지 않음 |

국가별 전체 함선·잠수함 총량은 기존 포트 OOB와 국력 규칙에 달린다. 이번 계약은 **추가 증원100척**이며 원본의 총121/132/214/211척 기대값을 포트 엔진 관측으로 복사하지 않는다.

## 검증과 완료 범위

이번 필수 정적 범위는 donor 전후 delta·기존50척 보존, 양 OOB의100척/5전대/각20척, 함명 고유성과 기존 시작 함명, 장비·설계·모항 연결, 여섯 지급 분기·guard·저장 경계, 세 raw 출력·후속 생성·정확한 역변환·거부 계약·원장과 무관 출력 보존이다. 공통 조립·선행 소유 gate 및 전체 validator의 기존 실패도 따로 확인한다. 아래 결과는 외부 작업 폴더의 실제 보고서를 구분해 읽는다.

| 층 | 현재 결과 |
|---|---|
| 읽기 소스 검토 | 원본 미커밋4파일·두 OOB 각각100개 ship/5전대, 현행 모항848의 부모918·KOR·기지3, 공용effect와 일반/중견·강대국 호출·기존 함명 pool을 읽기 대조 |
| 독립 소스·수량·분기 | `independent-submarine-review.json`: **70 PASS / 0 FAIL**. runtime 변경이 정확히3경로, 양OOB100척·각20×5·함명·설계·항구·guard·기존50척·과거lock 보존 확인. 여섯 시작/DLC 사례는 **공용helper 소스 모델**이며 호출 구조 보존은 별도 확인. 실제 여섯 새 게임 실행이 아님 |
| 후속 생성·역변환·거부·원장 | `successor-contract-fixtures.json`: **144 PASS / 0 FAIL**. 새도구+기존공개chain6개, 총7모듈에서3runtime의 forward/멱등성/historical/미확인변경 거부·경로별칭, owner focus/other의 Path-key 주입, 원장 왕복·실제December CLI wrapper를 확인. variant·모항·guard·metadata 변형 거부와 마지막3번째파일이 미확인일 때 preflight쓰기0도 확인 |
| 후속 적용·원장 적용 | 사전3파일 정합을 통과한 `--apply`, `--ledger-apply` 완료. 최초거부와 소스초안 수정 이력은 아래에서 구분 |
| 공통 조립·선행 CLI·공백 | `scoped-cli-checks.json`: **9 PASS / 0 FAIL**. 공통 조립227출력·12,609조각·0stale, native 원장 `--check --refactor-only`, 공백 검사, 새 잠수함·December·말단 Manchurian의 raw/ledger 각2개 확인. native 전용 원장 검사는 무관 행 검증을 대신하지 않음 |
| 수정 전 전체 정적 | `validation-before.log`·`validation-before.json`: **18 PASS / 0 WARNING / 88 ERROR**, exit1,222.74초. 현재 작업의 수정전 실행이며 과거12월5일 수치를 재사용하지 않음 |
| 수정 후 전체 정적 | `validation-after.log`·`validation-after.json`: **20 PASS / 0 WARNING / 88 ERROR**, exit1,264.20초. `static-validation-comparison.json`에서 ERROR 원문 multiset이 수정 전과 정확히 동일해 추가0·제거0, WARNING 동일, 기존 PASS 탈락0. 새 잠수함 raw/ledger gate2개만 PASS 추가. **전체 통과가 아니며** 기존88오류는 이번 수정의 해결 범위 밖 |
| 외부 입력·설정·캐시 보존 | `external-preservation-review.json`: RT56 **28,862파일**의 경로·크기·SHA-256 변경/추가/삭제0, 현재 manifest·전체 Workshop registry 바이트·활성 source cache·기록된 descriptor/launcher-settings/dlc_load/settings 동일. 검사 범위의 원본을 수정하지 않은 근거이며 전체 RT56 호환/게임 실행 증거가 아님 |
| 최종 파일 범위·보존 | `final-scope-preservation-review.json`: 기준16,158→현재16,171경로. 기존 변경 정확13·추가 정확13(capsule10+이 기록1+도구/lock2), 삭제0·범위 밖0. 과거 capsule1,183파일·기존37lock·선택 원본4파일·기존 캐시21파일/1,088,888바이트·branch/HEAD 보존, 저장소 신규 시험 산출물0 |
| 문서 연결·도표 유지 | `documentation-link-review.json`: 변경 활성 문서5개+capsule README의 상대 링크290개·누락0, 관련 Mermaid6블록 동일. 문서 링크와 편집 원본 보존의 확인이며 새 렌더·게임 UI 검증이 아님 |
| 로드·UI·실행 효과·정상 진행 | 미실행. RT56 대조·C0/C1·100척 실수량·5전대 표시·모항·함명·DLC 분기 확인 대기 |
| 저장·장기·멀티플레이 | 미실행. 신규 저장 왕복·변경 전 저장의 미소급 동작·장기AI/전투·멀티플레이 보장 없음 |

최초 계약 fixture는 **142 PASS / 2 FAIL**이었다. December의 raw 원장 검사를 후속wrapper와 같다고 가정한 항목과 존재하지 않는API를 호출한 항목의 fixture 오류다. `history/successor-contract-fixtures-first.json`·`.py`에 원본을 보존하고 실제CLI구조에 맞춰 검사만 교정했다. 최초실패를 생산 출력 결함이나 전체통과로 기록하지 않는다.

최초 `--apply`는 legacy 기여주석의 `Port the legacy Korean` 문구가 초안의접두어가정과 달라 사전검사에서 중단했다. 고정선조의 실제 `Port the `접두어 증거를 사용하도록 고친 후3출력과 원장을 적용했다. `first-preflight-history.json`은 **root 구현담당자가 보고한 최초쓰기0사실**과 이후독립70/0확인을 구분하며 최초실행의쓰기수를 독립관측했다고 표시하지 않는다. 런타임 적용전 tool초안 검토에서 함선설정 비교의 이름정규화범위(`version_name`보존·`count=1`)와 capsule상위경로link검사도 보완했다. 이들은 최종게임runtime 적용뒤 발생한 결함이 아니며 기존source·과거lock·게임설정은 바꾸지 않았다.

외부 보존 helper의 최초 `KeyError('exists')`는 동적 descriptor 기준선의 필드가 항상 있다고 가정한 검사 도구 오류다. 최초 이력을 외부 `history/`에 보존하고 `.get` 사용으로 입력 필드 가정을 교정한 후 재실행 exit0을 확인했다. 게임 파일을 고쳐 보존 검사를 통과시키거나 최초 실패를 누락하지 않는다.

이번 환경에서는 `python` 명령 별칭과 `py -3`로 인터프리터를 실행할 수 없어 기존 **`C:\Users\jaewo\AppData\Local\Programs\Python\Python312\python.exe`**를 `-B`로 재사용한다. 위 일반 CLI 안내와 실제 실행 파일 위치를 구분한다. 새 인터프리터·라이브러리를 설치하지 않으며 이 실행 환경 선택은 게임 동작 결함의 근거가 아니다.

아키텍처 D05/D13/D14/D21의 startup→국가 효과→DLC OOB·자격/중복 guard·새 게임/저장 구분은 같다. D08/D20/D22의 선택 capsule·후속 소유자·정확한 역변환·원장도 같은 관계이며 이번 세 경로의 구체 담당만 추가된다. 따라서 Mermaid 정본·항상 다크 PNG/SVG·갤러리·manifest는 **의도적 유지**하고 렌더하지 않는다. 현재 수량·소유권 설명만 [생성 안내](../architecture/source-and-generation.md)와 [수명주기](../architecture/load-and-lifecycle.md)에 연결한다.

기존 저장소 `tools/__pycache__/`의 **21파일·1,088,888바이트**를 읽기 확인했다. 기존 실행 캐시의 외부 이관·정리는 미결이며 이번에 이동·삭제하지 않는다. 원본의 시험 PNG4개·815,391바이트도 원본의 별도 미결 이력이며 포트 시험 결과로 합산하지 않는다. 새 자료는 위 외부 작업 폴더에만 둔다. Git 커밋·푸시·외부 설정 변경·패키징·업로드·발행은 수행하지 않는다.
