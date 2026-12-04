# 원본 HOK 정렬 리팩터링·폴더화 구현 기록

구현 착수2026-12-03, 후속 실행 확인2026-12-04, Asia/Seoul. 상태: **구현 반영·소스/도구·R0/C0/C1 짧은 실행 확인, 저장 최종화에 제한 있음**. [원복 후 계획](../plans/2026-12-03-project-refactoring-plan.md)에 대한 사용자의 구현 요청으로 작업했다. 공통 HOK의 실제 폴더명·파일명·역할·분할 기준을 우선 따르고 필요한 RT56 예외를 출력별로 기록했다. 아래 소스·정적·실제 실행·저장 결과의 범위를 구분한다. 실제 편집 전에는 [편집 원본 안내](../HOK_RUNTIME_SOURCE_LAYOUT.md)를 읽는다.

## 기준과 보존 범위

| 항목 | 이번 작업의 기준 |
|---|---|
| 호환판 | `C:\hoi\hearts_of_korea_Road_to_56`, `feat/korean-focus-update-20260922@9eac565f9bc8b9be2a79aec4dafc014c5ca90288` |
| 작업 시작 변경 | 앞선 문서화의 `README.md`, `docs/README.md`, `docs/architecture/README.md`, 미추적 계획서. 이 변경을 보존하고 구현을 이어감 |
| 외부 작업 경로 | `C:\hoi\test\hok-rt56-aligned-refactor-20261203-01\`. helper·검사·백업·보고서·렌더 자료·로그 증거는 여기에 둠 |
| 이번 기준 사본 | 위 경로의 `source-before/`, `baseline.json`. Git 데이터를 제외한 기존2,735파일을 경로·크기·SHA-256과 함께 보존 |
| 구현 전 게임 출력 | `runtime-before.json`:1,534파일·162,983,928바이트. 출력 경로·바이트와 개별 정의 이관의 비교 기준 |
| HOK 원본 | 읽기 전용 `C:\hoi\hearts_of_korea`, `ede3a97ffac2cbae289caa3578506d639994ea87` 위 미커밋 구조 포함. 실제 파일 지문은 `donor-fingerprint.json` |
| RT56 | 읽기 전용 Workshop820260968, 실제 manifest `5733458096425594575`. `host-fingerprint.json`에 설치 파일 지문 보존 |
| 설치 게임 | launcher metadata `Operation Postern v1.20.1.0.0fd1 (724a)`, rawVersion `1.20.1.0`. descriptor의 기존1.19.* 선언과 구분 |
| 고정 입력 | 기존 source pin·lock·`docs/upstream/`·외부 활성 캐시의 역할과 바이트 유지. 캐시 지문은 `source-cache-fingerprint.json` |
| 원래 사용자 구성 | HOK 원본 + HOK anime + 기존 번역. RT56 호환판 구성이나 이번 구현의 실행 증거로 간주하지 않음 |

이번 범위는 구조 정렬이다. 기존 기능·수치·ID·이벤트 호출·scope·효과 순서·좌표·지도·영어/한국어 본문·바이너리 자산을 보존한다. 원본에 새로 생긴 콘텐츠나 helper ID를 통째로 가져오지 않는다. [ADR-0004](../decisions/0004-hok-korean-content-priority.md)의 HOK 한국 콘텐츠와 RT56 호스트 소유권을 유지한다.

## 구현 방식

기능별 원본→현재 호환판 담당→예정 편집 위치→게임 출력 대응을 먼저 외부 대장에 기록한다. 공통 기능의 경로와 역할은 원본을 따라가며, 순번 차이는 안정된 ID로 연결한다. 독립 정책·정의·등록 문맥을 편집 단위로 삼고 단일 엔진 명령의 종속 매개변수는 함께 관리한다.

원본처럼 개별 정의로 이관할 수 있고 현재 호환판의 생성 담당이 없는 항목은 실제 엔진 정의 파일을 분리한다. 기존 출력의 고정 경로와 writer·후속 처리·raw 검사 계약을 가진 항목은 원본의 대응 역할을 편집 원본으로 제공하면서 출력 바이트를 유지한다. 예외는 기능별로 근거를 남기며, 모든 파일을 일괄 조각화하는 기준을 사용하지 않는다.

공통 조립 입구와 내부 모듈은 원본의 `tools/build_runtime.py`, `tools/runtime_sources/`를 따른다. RT56 전용 도구는 기존 명령·import 계약을 유지하며 책임별 내부 소스를 정리한다. 생성 출력을 편집 원본과 동시에 수정하거나 과거 입력을 현재 바이트로 전역 투영하지 않는다.

## 실제 이관과 원본 대응

[소스 대응 인덱스](../data/HOK_RT56_REFACTOR_SOURCE_INDEX.json)는 기존 런타임1,534행을 모두 분류한다. 게임 출력과 편집 기준을 구분하며, 원본의 조립 대상은 원본 manifest의 `outputs[].parts`, 개별 정의는 실제 원본 leaf 파일을 안내한다. 옛 생성기 근거는 원래 경로·줄·심볼에 관한 자료이며 새 내부 위치는 [도구 소스 인덱스](../../tools/hok_rt56/module_index.json)로 추적한다.

같은 인덱스의 `feature_correspondence`는 중점1,025·결정332·scripted effect193·trigger99·사건484의 **2,133개 실제 정의 위치**에서 현재 편집 경로와 원본의 실제 편집 경로를 연결한다. 헤더 필드·shortcut은 기능으로 세지 않고 같은 ID의 반복 정의는 byte span으로 구분했다. 조사한5개 DB에서 같은 ID의 원본 대응을 찾지 못한283개는 이유를 기록하며 추측으로 대체 ID를 만들지 않는다. 범위는 위5개 DB의 편집 위치 조사이며 모든 게임 ID의 전수 의미·호출 검증이나 게임플레이 동등성 결과가 아니다.

| 영역 | 실제 적용 | 보존과 필요한 차이 |
|---|---|---|
| common·core |123출력·11,893조각, 직접 유지39파일, 원본 방식의 개별 정의 이관6개 원본→44실제 파일 | 생성 담당이 있는 출력은 바이트 유지. 개별 이관은39정의의 본문·순서와 namespace·wrapper 문맥 보존 |
| 중점 |1,025중점의 폴더를 트리 바로 아래 두고2자리 역할 파일과 `ai_will_do` 사용 | 원본과 공통인981폴더는 상대 경로까지 동일. 나머지는 RT56 일본 중점43개와 호환판 시민사회 legacy1개. 효과·배치·ID 보존 |
| presentation |104출력·716조각, 직접 유지73파일, 개별 이관2개 원본→7실제 GFX 파일 |101현지화 파일과 그 외 native 이관 대상 밖177기존 텍스트의 바이트 유지. 영어·한국어 별도 본문 보존 |
| 전체 조립 |227출력·12,609고유 조각 | 원본과 같은 공통 조립 경로·API, manifest 순서의 바이트 결합. 파일 수를 분할 목표로 삼지 않음 |
| 전체 개별 정의 이관 |8개 원본→51실제 엔진 파일,43새 경로 | 기존8경로도 유지. 새 ID 없이 원래 정의를 이관하고 원래 바이트를 재구성할 수 있게 기록 |
| 기타 유지 | 단일 책임112파일·자산/전역 테이블/메타데이터1,187파일 | 지도·바이너리·직접 정의와 생성 담당의 기존 계약 유지 |

개별 이관 대상은 대체 AI 계획, HOK 특성, 일본 결정 범주, 동적 보정, 게임 규칙, Ragnarok 사건, 무작위 지휘관 초상 등록, 기술 그림 등록이다. [개별 정의 이관 기록](../data/HOK_RT56_NATIVE_SOURCE_TRANSITIONS.json)은 원본 해시·새 출력·바이트 재구성 위치·정의/충돌 검토 근거를 유지한다. 새 출력은 원본 HOK의 실제 leaf 이름을 우선 사용했다.

공통/코어의 최초 대응은 외부 `common-core-mapping-proposal.json`, 적용 후 대응은 `common-core-correspondence-final.json`이다. 표시 영역의 대응은 `presentation/correspondence-preview.json`과 `correspondence-final.json`으로 구분한다. 두 영역 모두 이동 전 제안을 남기고 적용했으며, 이 자료는 현재 유지 인덱스로 연결한다.

기존 담당 조사 일부는 과거 원복 전 자료와 원래 도구를 재대조해 사용했다. 이번 기준 사본과 당시 도구의 본문은 같고14파일은 줄끝만 달라, 새 원본 해시와 이전 해시·줄끝 차이를 `owner-evidence-revalidation.json`에 기록했다. 과거 원시 바이트의 동일성이나 과거 검사의 재통과를 주장하지 않는다.

## 도구와 출력 계약

기존37개 `tools/*.py`는 명령·import 입구로 유지한다. 원래399개 책임별 Python 소스와 새 명시적 기능2개를 `tools/hok_rt56/` 아래에 두며 원래 입구 namespace·`__file__`·전역 참조·순환 import 문맥을 유지한다. 각 소스 단위를 독립 import 모듈로 취급하지 않는다. 새 공통 조립 도구는 원본의 경로·반환 API와 명령을 따른다.

기존 쓰기 입구는 등록된 편집 원본·출력과 이전 계약이 일치하는지 확인하고, 편집이 진행된 상태에서 예전 writer가 이를 무시하거나 덮어쓰려 하면 명확하게 거부한다. 읽기·기존 preflight·source pin·raw 검사는 그대로 두고 현재 소스 조립 검사를 별도로 추가한다. 현재 조각에서 게임 내용을 바꾸는 후속 작업은 기존 raw 계약의 전환을 함께 다뤄야 한다.

개별 정의 이관의 원장은 `--refactor-only`로 범위를 제한해 갱신한다. 기존 HOK source 행·원본 commit/blob/hash는 보존하고 이관된8행의 실제 출력 목록·해시·이유를 연결한다. 원장에 필요한 재구성만 명시적으로 수행하며 다른 도구의 읽기를 바꾸지 않는다.

`.gitattributes`는 기존 규칙을 유지하면서 원본 조각·Python composition 소스의 바이트와278개 조립/개별 출력의 실제 줄끝을 명시한다. 전역 Git 설정은 바꾸지 않는다. 새 검사·프로필·로그·백업은 외부 작업 경로에 둔다.

## 실제 검사와 남은 작업

| 단계 | 현재 확인한 결과 | 한계 |
|---|---|---|
| 작업 기준 보존 | 기존 소스 사본·호환판/HOK/RT56/캐시 지문 기록 | 게임 동작의 검증이 아님 |
| 구현 전 전체 정적 검사 | 실제 호환판 경로에서 `validation-before.log`, exit1. **7 PASS / 0 WARNING / 88 ERROR** | 기존 설치·입력 drift 등을 포함한 당시 결과. 아래 구현 후 대조와 구분 |
| 구현 후 전체 정적 대조 | `validation-after.log`, exit1. **8 PASS / 0 WARNING / 같은88 ERROR**. `static-validation-comparison.json`의 새 원인·제거 원인0, 소스 조립/개별 이관 gate1 PASS 추가 | traceback 소스 위치와 실제 원인 차이는 구분. 기존 정적 오류의 수선이나 전체 검사 통과를 주장하지 않음 |
| common·core 보존 | `common-core-verification.json`:15,498 PASS·0 FAIL.6개 이관 원본 재구성,39정의와 DB 전체 선언 순서, 나머지162기존 파일 바이트 보존 | 소스·등록 문맥 검토이며 실제 UI·실행 증거와 구분 |
| 표시 보존 | `presentation/verification.json`:104조립·716조각,101현지화 포함177기존 텍스트 바이트 유지,2개 이관 원본 재구성, 전체1,266 sprite 원시 정의 스트림 동일 | 실제 화면·모델·청취를 대신하지 않음 |
| 조립 입구 | `runtime-assembly-integration.log`:227 outputs,12609 fragments,0 stale | 현재 편집 원본과 디스크 출력의 일치 |
| 도구 소스 구성 | `tools-refactor/composition-verification-final.json`:455 PASS·0 FAIL | 원문 구성·메타데이터 범위. 원시 bytecode 동일성을 주장하지 않음 |
| 도구 동작 대조 | `tools-refactor/before.json`, `after.json`, `comparison.json`:37 import·29도움말 성공,27 probe의 값·오류 동일 | 새 `--refactor-only` 도움말 차이는 의도한 추가. 표본 동작을 모든 호출의 실행 증거로 일반화하지 않음 |
| 조립·쓰기·원장 fixture | `tools-refactor/runtime-tools-verification.json`:60 PASS·0 FAIL·파일 symlink1 SKIP | Windows 파일 symlink 생성 권한 부족. 실제 junction2건과 absolute/parent alias 거부는 통과 |
| 전체 출력·입력 보존 | `preservation-core.json`과 `preservation-final-fingerprints.json`:기존1,526파일 바이트 동일,8개 원본은 개별 정의에서 원래 바이트 재구성,43파일 추가·현재1,577파일, 보호 입력930개·기존 캐시21개 보존 | 현재 경로·바이트·원장·속성 검사. donor15,929·RT56 28,749·활성 캐시1,490파일 지문 대조도 불일치0. 게임 증거는 별도 |
| 원장 이관 |1,599행 중8행의 `output_path`, `output_sha256`, `reason`만 변경. `--refactor-only --apply` 뒤 `--check` 일치 | 다른 행·source commit/blob/hash·입력 pin 유지. 원장 통과로 게임 등록·실행을 주장하지 않음 |
| 게임 실행 | 아래 새 R0·C0·C1과 추가 R0_rules 관측 완료 | 과거 원복 전 실행 결과를 이번 소스의 통과로 사용하지 않음 |

도구 fixture의 최초57 PASS·1 FAIL·1 SKIP은 native 원장 재실행 때 경로까지 대문자로 바뀌던 결함을 찾았으며 `runtime-tools-verification-initial.json`에 보존했다. 이를 수정한58/0/1은 `runtime-tools-verification-before-alias-cases.json`, absolute/parent alias2건을 추가 확인한 최종60/0/1은 위 최종 파일로 구분한다. 도표 담당의 실제 코드 읽기에서 발견한 조건부 guard 설치도 최종 검사 전에 무조건 설치하도록 바로잡았다. 초기 migrator 코드는 개발 이력으로 외부에 보존한다.

CPython의 whole-module/section별 컴파일 문맥 때문에35모듈의 raw `co_code`는 달랐다. 원문 구성·전역 참조·27개 probe의 값과 예외를 별도로 대조했으며 bytecode 동일성을 근거로 동작 보존을 주장하지 않는다. 독립 문서 읽기에서 찾은 native6행의 빈 이유와 안내 명령의 누락된 `--check`도 유지 인덱스와 편집 안내에 바로잡았다.

추적 파일의 최초 whitespace 확인은 `tracked-diff-review.log`에 보존했다. 새 얇은 입구7개의 불필요한 끝 빈 줄만 정리한 뒤 구성455개와 해당 import를 재확인했다. 두 native 등록 껍데기는 기여 주석과 빈 구분 줄만 남는 형식이므로 해당 두 경로에만 `-blank-at-eof`를 명시하고 다른 whitespace 검사는 유지했다. 원본 재구성·해시·입력 검사를 면제한 변경이 아니다. 최종 `tracked-diff-final.exit`는0이다.

## 실제 게임 확인과 추가 대조

사용자가 앞서 명시적으로 승인한 R0·C0·C1 임시 `dlc_load.json` 구성과 새 게임·설정 복원 범위에서 컴퓨터 사용 스킬과 `@oai/sky`를 사용했다. 이번에는 실행 전 실제 사용자 구성인 HOK 원본+anime+English를 새로 보존했다. 능동적으로 바꾼 사용자 파일은 `dlc_load.json`뿐이며 launcher `.mod` 포인터·언어·자동 저장 설정은 바꾸지 않았다. 실제 언어는 기존 `l_korean`, disabled DLC 배열은 기존과 같은 빈 배열이었다.

| 구성 | 실제 checksum·대상 | 관측한 정상 UI·진행 범위 |
|---|---|---|
| R0 | `v1.20.1.0.0fd1 (a167)`, RT56만,1936 GER | 메뉴·정지 지도,1월1일12시→1월3일04시 정상 진행과 UI 종료. 번역 계층 없는 RT56 원시 키 표시도 기록 |
| C0 | `v1.20.1.0.0fd1 (8c1f)`, RT56+호환판,1936 KOR | 국가·정치/국민정신·중점 상세와 「공화국의 미래」 정상 착수, 결정 목록·육군/항공 기술 그림·기존 육해군 지휘관 초상,1월1일12→16시 진행. 저장은 기존 이름 충돌 때문에 클릭 전에 취소 |
| C1 | `v1.20.1.0.0fd1 (8c1f)`, KL+RTK+RT56+호환판,1936 KOR | 한국어 환영문·정치/국민정신·중점·결정, 같은 중점 정상 착수,1월1일12시→1월2일09시 진행. 아래 새 로컬 임시 저장의 같은 프로세스 재로드 |
| R0_rules | `v1.20.1.0.0fd1 (a167)`, R0와 같은 배열 | C0에서 관측한 설정 버튼 경고를 같은 동작으로 추가 대조.1936 GER 설정 화면에서 사용자 설정 버튼만 누르고 옵션 변경·새 게임 시작 없이 UI 종료 |

실행마다 새 프로세스를 사용했다. `runtime-observations.json`, `runtime-log-comparison-final.json`, 각 `runtime/<구성>/`의112개 로그와 총38장 스크린샷(R0 4·C0 16·C1 14·R0_rules 4)을 보존했다. 실제 게임 로그 원본은 사용자 데이터 폴더에 남긴다. 새 파일 경계의 checksum8c1f와 과거 source-only 구현의 ea85는 다른 관측이며 이전 빌드와의 멀티플레이 혼용을 검증하지 않았다.

C1의 활성 번역은 C0의 「자유-독립당 연정」을 「한국독립당」으로 표시했다. 이는 구성에 따른 실제 덮어쓰기 관측이며 이번 리팩터링에서 문자열을 고친 결과가 아니다. 7일 중점의 완료·실제25PP/사건 효과, 잠긴 결정 실행·다른 노선·무작위 지휘관/과학자/첩보원 모집·모든 기술 그림·청취·장기 AI·모든 DLC·멀티플레이는 검증하지 않았다.

### 사용자 설정 화면 경고의 발생 조건

최초 R0는 사용자 설정 버튼을 누르지 않았고 C0는 눌렀다. C0에서 `interface/frontendgamesetupview.gui(line1552)`의 `difficulty_setting_item`에 `background` 요소를 찾지 못한다는 경고가352회 추가됐다. 이 차이를 리팩터링 회귀로 단정하지 않고, 동일 R0 배열의 별도 냉간 실행에서 같은 설정 버튼을 눌러 **정확히 같은 경고352회**를 재현했다.

호환판은 해당 GUI와 `common/difficulty_settings/` 파일을 제공하지 않는다. RT56의 `00_difficulty.txt`에는352개 difficulty setting이 있으며, 이번 HOK native 게임 규칙3개와는 다른 등록이다. RT56·바닐라의 관련 GUI 블록은 줄끝을 제외하면 같고 `background` 선언도 있으므로 실제 생성/조회 실패의 원인까지 확정하지 않는다. 이전 다른 엔진·HOK 구성의 같은 경고는 역사 자료로만 구분한다. 이번에는 GUI를 수정하지 않았다.

`runtime-log-comparison-final.json`은 시간/게임 날짜 접두사만 제거한 실제 메시지를 보존한다. R0는649행/620고유, C0는1,004/621, C1은630/585, R0_rules는999/620이다. 두 호스트 대조 로그의 합집합 대비 C0 추가 고유 메시지는0개다. C1 추가3개는 아래 저장 최종화2개와 저장 재로드의 PRC 고문 정의 경고1개다. UI 조작·나라·저장 동작이 달라 메시지 수만으로 모든 기능의 동등성이나 무오류를 주장하지 않는다. 네 실행 모두 관측된 crash·fatal 패턴은 없었다.

### 로컬 저장과 복원 범위

C0에서는 보이는 기본 이름이 기존 저장과 충돌했고 지원되는 이름 입력이 적용되지 않아 저장을 누르지 않고 취소했다. C1에서는 새 날짜의 기본 이름 `KOR_1936_01_02_09`가 없음을 확인해 로컬 저장했다. 실제 게임 원본은 `save games/KOR_1936_01_02_09_temp.hoi4`,51,008,674바이트이며 외부 `runtime/C1/save-evidence/` 사본 SHA-256 `AAA69F17A0A6FBB7F2DD22694A5A4A29B224286F326422B1CF8639246F41CB20`과 같았다.

같은 프로세스의 일반 로컬 Load UI에서 이 새 임시 파일을 선택해1월2일09시 정지 지도·한국·진행 중 중점을 확인했다. 다만 `continue_game.temp`와 임시 저장을 최종 이름으로 rename하는 과정에 errno2가 남았고 재로드 때 `PRC_luo_ruiqing`의 고문 정의 경고가 있었다. **깨끗한 최종 저장 완료·프로세스 재시작 왕복·구 저장 호환은 미검증**이다.

`prior-runtime-evidence-comparison.json`은 이전 source-only 실행 전1,534개 출력과 이번 native 이관 전1,534개 출력, 두 RT56 28,749파일의 경로·크기·해시가 같음을 확인했다. 당시 C0 로그에도 같은 종류의 저장 rename·PRC 경고가 있었다. 다만 당시 C0와 이번 C1은 언어 구성·조작이 달라 파일시스템 원인을 입증하는 완전한 저장 대조 실험으로 해석하지 않는다. 이번 범위에서 저장 경로·원본·게임 코드를 임의 수선하지 않았다.

모든 시험 게임을 정상 UI로 종료한 뒤 `runtime-process-final.json`에서 HOI4 프로세스0을 확인했다. `runtime-profile-restoration.json`은 원래 설정/프로필5파일의 바이트·mtime 복원, 읽기 전용 모드 포인터48파일의 바이트·mtime 일치, 기존206저장의 크기·mtime 변경0과 현재1,577런타임 파일 변경0을 기록한다. 처음 없던 `continue_game.json`도 최종에 없다. 기존 저장의 전체 내용 해시나 전체 사용자 디렉터리 바이트 복원을 주장하지 않으며 다른 게임 생성 metadata/cache/log는 보존했다. 새 임시 저장1개는 게임 원본으로 사용자 폴더에 남겼다. 원래 HOK+anime+English 선택 구성은 복원했다.

## 구조 문서와 도표

로컬 아키텍처 다이어그램 스킬에 따라 D01/D08/D20/D22의 공통 조립·개별 정의·기존 writer 쓰기 경계를 바꾸고 기존 Mermaid 정본에서 항상 다크 PNG/SVG를 갱신했다. 기존 외부 Python3.12·Playwright·Mermaid 환경을 사용했으며 새 라이브러리를 저장소나 활성 캐시에 설치하지 않았다.

나머지34개 도표는 게임 관계와 Mermaid·이미지 바이트가 같아 유지했고 State 전용 갤러리·manifest도 유지했다. 렌더 helper·브라우저 프로필·스크린샷·보고서는 외부 `diagrams/`에 있다. `diagrams/documentation-review.json`에서 source/image 해시·로컬 링크·라이트 설정의 다크 유지·1440/420px 표시를 확인하며 문서 QA를 게임 검증과 합산하지 않는다.

최종 개발 소스 목록은 외부 `source-final-manifest.json`과 `final-inventory-review.json`에 남겼다. Git 데이터를 제외한15,803파일을 기준2,735파일과 비교해 기존 수정64개·추가13,068개, 삭제0·예정 밖 수정0·예정 밖 추가0을 확인했다. 문서 QA는 로컬 링크516개·이미지38개·다크/좁은 화면 표시에서 실패0, 추적 파일 `git diff --check`는 종료0이었다. 이 개발 소스 목록을 공개 패키지 allowlist나 릴리스 검증으로 사용하지 않는다.

기존 `tools/__pycache__/`의21파일·1,088,888바이트는 미결 정리로 보존했다. 이번 시험 출력은 저장소에 만들지 않았다. 이전 원복 전 자료는 계획서의 역사 경로로 남겨 두며 현재 기준 사본과 혼동하지 않는다. Git 커밋·푸시·패키징·게시·업로드는 수행하지 않았다.
