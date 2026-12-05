# 2026-12-06 원본 중점 이름 복원·왕정 설명 이식

상태: **한영 문구 반영 / 실제 호환판 UI 미검증**. 이 이름·설명이나 생성·출처 계약을 수정·재생성·검증하기 전에 이 기록, [현지화 스킬](../skills/hok-rt56-localisation-review/SKILL.md), [변경 영향 절차](../HOK_CHANGE_COVERAGE_REVIEW.md), [편집 안내](../HOK_RUNTIME_SOURCE_LAYOUT.md)를 읽는다.

**현재 한 키 후속:** 동시 진행된 [Yamato 영어 의미 검토](2026-12-06-yamato-english-review.md)가 `KOR_revenge_yimjin_desc`의 `the Yamato people`을 국가 환유인 `Yamato`로 교정했다. 현재 파일은 이 별도 후속을 포함한다. 아래 r1 검증과 동결 영어 원문은 교정 전 증거로 보존하며, 최종 통합 확인은 마지막 절에서 구분한다.

## 범위와 기준

사용자의 최신 `C:/hoi/hearts_of_korea` 업데이트 반영 요청을 구현 승인으로 적용했다. **제목36개와 왕정 설명42개, 언어별78값**을 선택 이식한다. 기존 중점·정신·결정·사건의 ID·보상·선행·기간·배치·AI·지도·저장 상태는 변경하지 않는다. 이전 병무청/사진/영어 정렬을 중복 이식하지 않으며 이번 커밋·푸시·업로드·설정 전환·게임 실행은 수행하지 않는다.

| 기준 | 이번 관측 |
|---|---|
| 호환판 | `feat/korean-focus-update-20260922@b078f66d85fdbcc5cafcdb5491b062426bd777f6`, 시작 시 작업 트리 깨끗함 |
| 직전 소스 보존 보완 | `b078f66d`는 `.gitattributes`9줄만 변경한 checkout 해시 보존 후속. 이번 작업에서 해당 규칙과 기존34lock의 바이트를 유지 |
| HOK donor | `4399eb29f71babcb74b777f79db587d1e229d892` 위 미커밋 문구·명세. HEAD만으로 새 문구를 식별하지 않음 |
| 실제 영어 출처 | 읽기 전용 `C:/hoi/Hearts of Korea English Translation Anime Modder's Edition`, `7631e8fd8e8a2c4d8dd62c97f51e525e661d4e2f` 위 미커밋2파일. 이번78개 모두 대응 번역이 존재 |
| 설치 게임 | `Operation Postern v1.20.1.0.0fd1 (724a)`, 설치 metadata 관측. 이번 실행 checksum이 아님 |
| RT56 | Workshop820260968, 설치/latest manifest `5733458096425594575`. descriptor·ACF 지문과 관련 물리 경로를 기록 |
| 현재 사용자 선택 | HOK 원본 + 원본 영어 번역, `l_korean`, `disabled_dlcs=[]`. RT56 C0/C1 구성·실제 소유 DLC·유효 우선순위 확인이 아님 |
| 외부 작업·증거 | `C:/hoi/test/hok-rt56-prose-update-20261206-01/`. `repository-before.json`16,129경로, `baseline.json`, 선택 `before/` 사본과 기존34lock 지문. 활성 source cache를 대체하지 않음 |

원본4399커밋에 이미 반영된 이전 한국 콘텐츠는 유지한다. 이전 선택 donor runtime37경로와 현재 source를 대조해, 이번 범위 밖 병무청 효과·조건·사건3파일은 마지막 빈 CRLF 한 줄(2바이트)만 제거됐음을 확인했다. `previous-selected-donor-review.json`과 독립 AST 검토에서 의미가 같으므로 **기존 호환판의 고정 바이트를 의도적으로 유지**한다. 형식만 다른 파일을 복사하려고 과거 source pin을 교체하지 않는다.

## 문구와 처리 대장

| 후보·사용처 | 처리 | 기대 의미·근거·한계 |
|---|---|---|
| 원작 공산·파시즘 제목59개 | changed34 / intentionally retained25 | donor가 원작 Workshop 출처와 대조해 복원한 간결한 이름. 이번에 실제로 다른34값만 반영. 원작 한국어와 실제 영어를 구분하고 기존 키/ID 유지 |
| 재벌 중점 이름2개 | changed | `KOR_confiscation_of_chaebol_assets`의 재벌 자산 국유화 / `KOR_taming_the_jaebeol`의 재벌 길들이기. 영어는 `Nationalise the Oligarchs' Assets` / `Tame the Corporate Oligarchs`; [기존 의미 선택](2026-11-09-chaebol-english-terminology.md) 유지. 두 설명은 미변경 |
| 공유 국군정보사령부 이름 | intentionally retained | 중점과 정신이 공유하는 기존 이름이 이미 같음. 원본의59직접 제목+공유 이름 검토를 이번36변경 수와 혼동하지 않음 |
| 복고 공통5·기존 왕정23설명 | changed28 | 미즉위 진입·대한제국 정통성·황권·백성에 대한 책무와 기존 강압/풍자를 정책별로 표현. 입헌 공유 황제행정7개와 환제국 공유 공채/형벌2개의 화자·목적도 함께 검토 |
| 왕정 후속AM14설명 | changed14 | 어전·행정·구휼·군제·기술의 의미 보강. 실제 즉위 후 발화와 즉위 전 접근 가능한 경로를 구분하며 새 보상·자동 사건을 약속하지 않음 |
| 중점 창·트리·선행 완료 안내 | changed display only |78키 모두 등록된 기존 중점의 명시/암시 소비자가 존재. 키 변경 없이 같은 제목/설명을 조회하며 진행·완료 조건은 그대로 |
| 연구 이름·표식·치환 | intentionally retained | 변경 제목은 명시 연구 이름/flag 저장 ID/`$KEY$` 소비자로 쓰이지 않음. 기존AM3제목의 연구 보너스 공유 이름, 여러 중점의 `land_doc_bonus`, 조건·효과 툴팁은 범위 밖으로 유지 |
| 입헌 전용21·환제국 전용/후속28설명 | excluded / intentionally retained | 공용 설명의 영향은 위 범위에 포함하되 전용 설명은 이번 donor delta에 없음. 정신·결정·사건·즉위 장소 안내·동적TT도 미변경 |
| 남만주·연해주·산둥·간도 등의 이름 | intentionally retained code | 새/복원한 서술과 기존 focus 대상의 의미를 대조. 표시 이름이 바뀌어도 기존 MAN 전쟁목표·행정/영토 효과·주/프로빈스 ID는 바꾸지 않음. 후보 값에 새 STATE/VP 치환·숫자 지도 ID 없음 |
| 실제 번역 provider | source checked / UI unresolved | 설치 RT56/바닐라/KL/RTK에서78키의 다른 정의 없음. `replace_path`, 실제 로드 승자·길이/잘림·화면 의미 확인을 대신하지 않음 |

전체 변경은 `korea_focus`64값(제목36·설명28)과 `HOK_KOR_royal_followup`14설명이다. 대응 한국어·영어를 각각 적용하여 총156값이며 신규 키는 없다. 기존 [영어 정렬](2026-12-05-english-alignment.md)의123값과 이번 후보 집합은 겹치지 않아 해당 값은 모두 보존한다. 이름을 복원한다는 이유로 기존 선언풍 설명을 되돌리거나 다른 정신/기관 이름까지 전역 치환하지 않는다.

## 편집 원본·출처·재현

`src/runtime/presentation/localisation/english/`·`korean/`의 **본문10조각+헤더4조각**을 수정하고 기존 조립기로4출력을 재생성했다. 양 언어 header 바로 뒤 동일한 영어 기여 주석을 추가하며 BOM·기존 header·주석·키·순서·버전·보호 토큰·비대상 바이트를 유지한다. donor의 양 채널 한국어 본문 계약을 가져오지 않는다.

현재 출력은 다음4개다.

- `localisation/english/korea_focus_l_english.yml`
- `localisation/korean/korea_focus_l_korean.yml`
- `localisation/english/HOK_KOR_royal_followup_l_english.yml`
- `localisation/korean/HOK_KOR_royal_followup_l_korean.yml`

[별도 도구](../../tools/upstream_prose_update.py)·[새 잠금](../../tools/hok_prose_refresh_lock.json)·[선택 입력](../upstream/hok-prose-update-20261206/README.md)이 정확한4선조/최종 출력·78값/언어·출처를 관리한다. 2026-10-03의 기존 `hok_prose_update_lock.json`과 구분한다. 원본15입력(4출력·9편집 조각·두 관련 계획), 실제 영어2파일·HEAD/status와 기존34lock 지문을 고정하고 이전 계층의 입력을 덮어쓰지 않는다.

기존 `english_alignment`의 말단에서만 새 문구를 적용한다. 현재 새 출력부터 독립 raw 검사를 하고, 정확히 확인된 새 바이트만 **prose→alignment→기존 계층** 순서로 역변환한다. 전역 `Path`/파일 읽기 대체나 모르는 입력의 허용을 추가하지 않는다. 원장도4행의 최종 해시·출처만 갱신한다. [소스 대응 인덱스](../data/HOK_RT56_REFACTOR_SOURCE_INDEX.json)의4행에 후속 기록과 현재 해시를 연결하되 과거 baseline·기능 정의/위치·요약 수는 유지한다.

원본 두 계획의 과거 작업·검사·실행·외부 사본 경로는 source-specific 이력이다. 원작 제목의 복원 근거와 이번 포트의 선택 이식을 구분하며 HOK 저작·번역 기여를 보존한다. donor 기록의 현재 플레이셋 관측을 이번 baseline으로 가져오지 않는다.

## r1 수행한 확인과 남은 항목

필수 범위는 정확한78후보/호출·공유 분기, 한영 의미·서술 강도·숫자/치환·BOM·비대상 바이트, 원작 제목/재벌 의미 선택·왕정 조기 진입, 실제 생성 원본/출력·현재 raw/과거 역변환·거부 분기·원장4행, 기존 작업/입력 보존과 전체 정적 전후 대조다. 실제 게임·사용자 설정 변경은 수행하지 않는다.

| 확인 | 실제 결과·증거 |
|---|---|
| 변경 전 전체 정적 | 동결한 깨끗한 시작 tree에서 `validation-before.log`:14 PASS /0 WARNING /88 ERROR, exit1. 완료까지 repository 쓰기를 보류하여 이번 전후 비교 기준으로 사용 |
| 조립 | `build_runtime.py --write`:4출력 갱신. `--check`:227출력·12,609조각·0 stale |
| 독립 현지화 | `localisation/prose-validation.json`:380 PASS /0 FAIL. 정확한78값/언어·14조각·4출력, 전체 키/버전/순서·BOM/header·보호 토큰·비대상 바이트·이전 영어123값 보존.78쌍 의미 전체 재독은 `semantic-review.json`에 구분 |
| 독립 source/소비자 | `audit/prose-source-coverage.json`:184 PASS /0 FAIL.78암시/직접 중점 사용처·42설명과 공유 분기·명의/연구 이름·표식 비변경·provider0·병무청3파일 형식 차이와 AST 동일성 확인. 최초 Git LF/checkout CRLF 비교의 검사 가정 문제는 별도 이력으로 보존 |
| 실제 포트 재대조 | `audit/prose-port-coverage.json`:204 PASS /0 FAIL. 최종78한국어는 donor,78영어는 실제 번역과 정확히 일치. 키/버전/순서/BOM·비대상 값을 보존하고 선택값·새 기여 주석의 역변환으로 실제 이전 바이트 재구성 |
| 독립 보존 확인 | `audit/prose-preservation-review.json`:26 PASS /0 FAIL.107전체 locale 중4개만 변경·나머지103개 바이트 동일,14등록 조각 외12,595조각 동일,4출력의 실제 manifest순 결합 일치, 조립 manifest 전체 동일. 게임플레이·지도·그림·기존34lock·인덱스의 과거 baseline/기능/summary 보존. 최초 전체 locale 개수를 잘못 가정한24/2 결과는 별도 이력에 보존 |
| 새 계약 fixture | `contracts/prose-contract-fixtures.json`:1,729 PASS /0 FAIL =73기능/출처/선조 확인+34기존lock 바이트+무관원장1,622행.4파일 forward/역변환/멱등성·경로별칭·알 수 없는 입력·출처/metadata/중복키/경로/원장 변조 거부, prose→alignment 순서와 기존 English apply의 후속 보존/쓰기0 확인 |
| 최종 CLI·원장 | 새 prose raw/원장, 기존 영어 정렬·ideological·December raw/원장과 native `--refactor-only` 모두 통과. 현재1,626행 중4행의 출력 해시/후속 출처만 변경. 조립227/12,609/0 stale, 명령 한정 `git -c core.whitespace=cr-at-eol diff --check` exit0 |
| 수정 후 전체 정적 | `validation-after.log`:16 PASS /0 WARNING /88 ERROR, exit1. `static-validation-comparison.json`에서 동결한 수정 전14/0/88과 ERROR 원문 multiset 동일·추가/제거0 확인. 새 raw/원장 gate2개 추가이며 **전체 통과 아님** |
| r1 범위·외부 보존 | `final-preservation-review-r1.json`:당시 시작16,129경로 기준 삭제0, runtime 변경이 위4locale 경로와 정확히 일치. 당시 기존34lock·선택 donor/영어 입력·외부 descriptor/설정/metadata·기존 캐시21파일 지문 차이0, Git HEAD 유지, 활성 수정문서 링크 누락0 |

전체 검사 실행 중 새 도구의 source-manifest/선조/입력 metadata 일치 조건을 보강했다. 이때 runtime·lock·입력은 바뀌지 않았으며 최종 코드로 위 raw/원장 CLI와1,729항목 fixture를 확인했다. 전체16/0/88 결과를 그 이후 다시 실행한 것으로 기록하지 않는다. 공백 검사는 이미 고정한 CRLF를 변환하거나 전역 Git 설정을 바꾸지 않고 명령에만 옵션을 적용했다.

기존88오류는 환경의 과거 source/schema pin 차이·상속 중복 현지화 등이며, 이번 문구 변경으로 임의 수선하거나 핀을 완화하지 않는다. 소스·합성 계약 확인을 엔진의 로드/UI·효과·저장 통과로 표현하지 않는다. 실제 C0/C1의 새 이름·긴 왕정 설명·인용/줄바꿈·고정 높이에서의 잘림·번역 승자는 **미검증**이다. 보상·AI·장기/DLC/멀티플레이/구 저장 검증을 새로 수행한 결과도 아니다.

기존 저장소 `tools/__pycache__/`21파일·1,088,888바이트는 **정리 미결**로 보존한다. 새 helper·fixture·보고서·사본은 외부 작업 경로에 두고 활성 source cache·이전 보관소를 이동하거나 덮어쓰지 않는다.

## 구조 설명과 도표

D11/D26의 기존 키 조회·D05/D06의 중점/공유 호출·D08/D20/D22의 고정 입력/정확한 후속/역변환/원장 관계는 같다. 이번 구체 source/lock 담당과 현재 문구는 [표시 설명](../architecture/presentation-assets.md), [생성 설명](../architecture/source-and-generation.md)에 추가한다. 관계·ID·호출은 바뀌지 않아 Mermaid 정본·항상 다크 파생물·갤러리를 유지하며 새 렌더/게임 UI 결과를 주장하지 않는다.

## 동시 의미 검토와 최종 통합

최종 출처 확인에서 실제 영어1키가 `9f7a5070…cf5a`의 `the Yamato people`에서 `89a90adb…781d`의 `Yamato`로 갱신된 것을 발견했다. 별도 작업이 이미 같은 편집 조각·출력·[후속 잠금](../../tools/hok_english_prose_review_lock.json)·source capsule에 반영한 상태였으므로 이를 덮어쓰거나 r1을 재봉인하지 않았다. 한국어의 국가 환유를 보존하며 다른77영어·78한국어·기존123영어 정렬값은 그대로다.

활성 r1 lock `052117a7d1252ba726ff9f51445ef16c760272241f5b2bedc8bd6fb508318eb5`와 동결 source manifest/영어는 보존한다. [r1 추가 이력](../upstream/hok-prose-update-20261206/history/r1/manifest.json)의3입력은 활성 r1과 같은 바이트이고, 보관 checker는 이미 review 연결을 포함한 **아카이브 시점** 소스다. r2 재봉인은 수행하지 않았다. 현재 최종화는 alignment→prose→review, 역변환은 review→prose→alignment 순서다. r1 원장4행 위에서 후속은 같은 영어 행의 최종 해시·출처만 한 번 더 갱신한다.

통합 검토에서 별도 `english_prose_review.py`의 원장 쓰기 경로에 containment/link 확인이 빠진 것을 발견해, 기존 계약과 같은 절대경로·상위 이탈·symlink/junction 거부를 추가하고 현재 도구 metadata를 갱신했다. 이 보완은 문구·runtime·lock·source 바이트를 바꾸지 않는다. 최초43 PASS/1출처 동시 갱신 결과와 후속 검사를 구분한다. 아래 최종 검사는 이 별도 계층까지 포함하며 r1의380/204/1,729나 최초16/88을 다시 세지 않는다.

| 최종 통합 확인 | 실제 결과·한계 |
|---|---|
| 한 키·도구·경로 검토 | `audit/combined-yamato-review.json`:42 PASS /0 FAIL. 현재78값/언어가 최신 선택 source와 일치,1값/1조각/1원장 행의 후속·r1사본 보존·새 도구 지문 확인. 정상/절대/상위경로·실제 외부 junction과 메모리 symlink 분기를 확인. 실제 symlink 생성2사례는 Windows 권한1314로 미검증이며 메모리 분기 확인으로 대체 통과 처리하지 않음 |
| 현재 출력·원장·조립 | review와 prose, alignment·ideological·December의 raw/원장 검사 통과.227출력·12,609조각·0 stale. 기존 r1 lock/source-manifest/영어 사본을 그대로 보존 |
| 최종 전체 정적 | `validation-final-combined.log`:16 PASS /0 WARNING /88 ERROR, exit1. 마지막 경로 검사 보완과 한 키 후속을 포함한 실행이다. `static-validation-final-comparison.json`은 이번 동결 전14/0/88의 ERROR 원문88개와 동일·추가/제거0을 확인. 전체 통과나 게임 화면 검증을 뜻하지 않음 |
| 최종 보존 | 갱신한 `final-preservation-review.json`에서 runtime4경로·이전34lock·선택HOK/외부설정/캐시 보존을 확인. 실제 영어 원본1파일의 동시 변경은 별도 drift로 기록하고89a90adb…781d가 review의 교정 source와 같은지 확인하며, 원본 바이트가 계속 같았다고 주장하지 않음 |

마지막 보존 대조에서 Steam 전체 `appworkshop_394360.acf`의 hash도 달라져 `workshop-registry-drift-review.json`으로 분리했다. RT56의 설치/latest manifest3값은 모두 기존 `5733458096425594575`와 같고 descriptor hash도 같다. 전체 Workshop registry metadata 변경을 RT56 콘텐츠 갱신이나 해당 registry 바이트 보존으로 표시하지 않는다. descriptor·게임 버전·기록한 사용자 설정의 hash는 그대로다.
