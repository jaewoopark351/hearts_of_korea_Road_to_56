# 2026-12-09 독일 잠수함 도입 배경 이식

상태: **소스 구현·정적 범위 확인 / RT56 실제 UI 검증 대기**. 전체 정적은 **22 PASS / 0 WARNING / 기존과 동일한88 ERROR**로 전체 통과가 아니다. `kor_events.5.d`의 해군 서사, 두 언어 편집 조각 또는 생성·역변환·원장을 검토·수정·재생성·검증하기 전에 이 기록, [선택 입력](../upstream/hok-submarine-lore-20261209/README.md), [편집 안내](../HOK_RUNTIME_SOURCE_LAYOUT.md), [현지화 검토 스킬](../skills/hok-rt56-localisation-review/SKILL.md), [변경 영향 절차](../HOK_CHANGE_COVERAGE_REVIEW.md)를 읽는다. [앞선100척 이식](2026-12-09-korean-submarine-reinforcement-port.md)의 수량·실적과 이번 문구 변경은 별도다.

## 범위·기준·입력 역할

사용자가 원본의 새 해군 설명 반영을 승인했다. 기존 `kor_events.5.d` 한 키에 독일 잠수함의 장기 도입 배경을 추가하고 한국어와 실제 영국 영어를 제공한다. 이는 맞춤법 수정이 아닌 설정·서사 보강이며 게임 효과를 추가하는 작업이 아니다. 원본·외부 영어 번역 저장소·RT56·설치본·사용자 설정은 읽기 전용이다. 기존100척 작업과 다른 미커밋 변경을 보존하며 게임 실행·설정 변경·정리·Git 커밋/푸시·배포는 수행하지 않는다.

| 기준·위치 | 역할과 경계 |
|---|---|
| 호환판 | `C:\hoi\hearts_of_korea_Road_to_56`, `feat/korean-focus-update-20260922@73a3c4386757a9802686a703bf52fbdd979bb2d8`. 기준선 runtime1,607·전체16,171경로·기존 dirty26. 앞선100척 이식을 포함한 미커밋 작업 위 후속이며 깨끗한 시작으로 기록하지 않음 |
| HOK 원본 최초 관측 | `C:\hoi\hearts_of_korea`, `feat/korean-focus-expansion-ai@c196e2478f3b87a9fba388e1de237ad531fbf468`와 미커밋9파일. 최초 기준선으로 보존. 이전100척3runtime는 그대로이며 새 실질 변경은 한 키의 locale2출력·header2·공통 본문1, 원본 사건 문서의 후속 기록 |
| 작업 중 원본 출처 전환 | 외부에서 `8847671d58b9f40c46fd43b2cdaa6147b306d3a2`로 커밋됨. 제목 `Expand starting submarine force and add procurement lore`, 17:34:38(Asia/Seoul), 현재 작업 트리 clean. `source-state-transition.json`에서 최초9파일 모두 크기·SHA-256 동일을 독립 확인한 뒤 이번 lore 입력을 `reviewed-commit-snapshot`으로 고정 |
| RT56 관측 | Workshop `820260968`·manifest `8476489809038358872`·28,862파일. 앞선100척 작업과 같은 관측이며 이번 서사만으로 전체 호스트 갱신/호환을 보장하지 않음 |
| 현재 사용자 선택 | 원본 HOK + `the greatest` + `anime` + `Korean names`의4모드, `disabled_dlcs=[]`. 원본 영어 번역·RT56 호환판은 선택되지 않음. 이전100척 작업의 원본+영어2모드 관측은 그때의 이력이며 이번 정본으로 사용하지 않음. 설정은 읽기만 수행 |
| 선택 원본·선조 | `docs/upstream/hok-submarine-lore-20261209/`. 선택 donor·이전 호환판·현재 적용값과 문서 출처를 구분. 실제 목록·해시는 capsule manifest와 새 lock이 기준 |
| 후속 소유 도구·잠금 | `tools/upstream_submarine_lore.py`, `tools/hok_submarine_lore_lock.json`. 한국어/영어2출력의 정확한 후속과 역사 비교·원장 연결 |
| 보존 기준 | 이전38lock·과거 capsule·조립 manifest baseline·100척 runtime·기존 dirty 작업 유지. 원본의 양 채널 한국어 본문 정책을 호환판에 가져오지 않음 |
| 외부 작업 자료 | `C:\hoi\test\hok-rt56-submarine-lore-20261209-01\`. 새 helper·기준 사본·검사 보고서의 위치이며 유지 입력 capsule·활성 source cache와 역할이 다름 |

원본의 외부 커밋은 이번 에이전트가 수행한 Git 작업이 아니다. 최초 prepare는 HEAD 단정에서 중단했으며 root 보고상 새 tool 소스 외에 runtime·편집 조각·lock·capsule을 쓰지 않았다. 최초 `c196e24`+dirty9 기준선은 유지하고 `source-state-transition.json`의9파일 동일성이 확인된 뒤 이번 lore만 `8847671`의 `reviewed-commit-snapshot`으로 고정했다. 선택6입력의 동일성과 전체9변경 payload의 동일성을 각각 보존한다. 앞선100척 이식의 `c196e24`+dirty 출처·과거 capsule·이전38lock은 새 커밋에 맞춰 바꾸지 않는다.

## 원문과 영어 의미 검토

새 문단은 일본의 영국 군함 도입과 수상함대 우위에 대응해 한국이 지난10년 독일 잠수함을 대량 구매하고 기술 협력을 이어 왔다는 설정이다. 먼저 들여온 함정의 최근 개장·장비 표준화와, 계속되는 정비·승조원 양성·독일산 부품 확보의 예산 부담도 설명한다. **100척 같은 고정 함선 수를 넣지 않는다.** 기존 해군의 부패·군축·사기 저하를 비판하는 나머지 본문은 보존한다.

영어 의미 검토에서는 장기 도입과 지난10년의 기간, 대량 구매·기술 협력의 목적, 최근 개장·표준화의 완료, 계속되는 비용 압박을 각각 대조한다. 격차를 메우려는 목적을 이미 일본 함대와 동등해졌다는 성공으로 바꾸지 않는다. `standardised` 등 기존 영국 영어를 따르며 고정 수량·추가 기술 성과·새 정치적 평가를 넣지 않는다. 제안 번역은 의미·시제·논조를 보존하는 것으로 독립 읽기 확인했다. 독일산 부품의 원산지를 직접 표현하도록 `parts from Germany`를 최종 **`parts made in Germany`**로 정밀화했다. 나머지 제안문은 유지하며 실제 생산 출력과 검사 결과는 아래 실적에서 구분한다.

원본 English 출력도 한국어 본문이며 별도 원본 영어 번역의 기존 `kor_events.5.d`에는 새 문단이 없었다. 따라서 이번 영어는 기존 포트 영문을 유지하면서 새 문단만 의미 번역하는 계층이다. 확정 영어는 외부 작업의 `english-paragraph.txt`와 유지 capsule의 `translation/english-paragraph.txt`에 역할을 나눠 보존하며 후자가 후속 재현의 고정 입력이다. 별도 번역 저장소나 그 과거 동결본을 수정하지 않는다. [언어 ADR-0003](../decisions/0003-localisation-contract.md), [기존 영어 이식](2026-10-20-english-localisation-import.md), [HOK/RT56 소유권 ADR-0004](../decisions/0004-hok-korean-content-priority.md)를 따른다.

## 편집·생성·소비 경로

| 대상 | 편집 원본 → 게임 출력 |
|---|---|
| 한국어 설명 | `src/runtime/presentation/localisation/korean/korea_event_l_korean/country_events/001.part` → `localisation/korean/korea_event_l_korean.yml` |
| 영어 설명 | `src/runtime/presentation/localisation/english/korea_event_l_english/country_events/001.part` → `localisation/english/korea_event_l_english.yml` |
| paired 기여 주석 | 각 언어의 `header_and_provenance/000.part`와 본문 키 앞에 같은 날짜·영어 주석. 기존 BOM·locale header·줄끝·키 순서를 보존 |

기존 본문2조각·header2조각만 편집하고 공통 `tools/build_runtime.py --write`로2출력을 조립한다. 생성 출력만 손으로 고치지 않으며 manifest·다른 조각·기존 baseline은 유지한다. 현재 `upstream_submarine_update.py`의 경로별 말단 후속이 lore의 정확한 finalize/historical/ledger 처리로 이어진다. 선행100척·영어·December의 과거 계약을 삭제하거나 일반 읽기를 과거 바이트로 치환하지 않는다. 원장도 두 언어 출력의 해시·후속 출처만 갱신한다.

후속 소유자의 입구는 다음과 같다. `--apply-sources`는 현재2출력과4편집 조각 모두가 알려진 선조/최종 바이트인지 먼저 확인한 뒤4조각만 쓴다. 생성 출력을 직접 수정하지 않는다. 명령 안내 자체가 새 실행·수정 승인은 아니다.

| 순서·명령 | 책임 |
|---|---|
| `python -B tools/upstream_submarine_lore.py --apply-sources` | 전체 사전 확인 뒤 허용된4조각만 적용 |
| `python -B tools/build_runtime.py --write` → `--check` | 공통 manifest의 순서로2언어 출력을 조립하고 현재 조각과 일치 확인 |
| `python -B tools/upstream_submarine_lore.py --ledger-apply` | 두 언어 출력 행의 후속 해시·출처 갱신 |
| `python -B tools/upstream_submarine_lore.py --ledger-check`·`--check` | 정확한 원장·raw 출력·소유 계약 확인 |

## 변경 영향·처리 대장

| 후보·분기 | 처리 | 의미·근거·확인 경계 |
|---|---|---|
| `kor_events.5.d` KO/EN | **changed** | 독일 잠수함 장기 조달 문단만 추가. 기존 본문의 표현·논조·기간·정치 서술과 나머지 키 유지 |
| 중점 `KOR_daehanminguk_haegun` → 사건5 | **intentionally retained** | `080_focus_KOR_daehanminguk_haegun/04_completion_reward.part`의 `country_event` 호출. 기존 해군경험30·외부조선소3·AAT MIO 안내는 그대로 |
| 사건5의 등록·설명·선택지 | **intentionally retained** | 포트는 `src/runtime/core/events/korea/korea__007_kor_events_5.part`를 manifest로 `events/korea.txt`에 조립. donor의 별도 사건 파일을 추가하지 않음. 설명 키·triggered-only·그림·`필승?`/`Victory?`·AI가중치10은 유지하며 선택지에 효과를 넣지 않음 |
| 제목·선택지·그림 | **intentionally retained** | `kor_events.5.t`, `.5.a`, `GFX_report_event_usa_destroyers` 보존. 새 키·sprite·payload·공개 변수/flag 없음 |
| 시작 잠수함·기술·모듈·모항·저장 | **intentionally retained / excluded** | 이전100척·각20×5·eligible/granted·모항848과 모든 gameplay는 이번 문구 작업의 변경 대상 밖. 사건 문구로 새 지급·부품비 차감·독일 의존 효과를 만들지 않음 |
| RT56·KL·RTK·외부 영어 후보 | **excluded / unresolved** | 읽은 RT56/KL/RTK localisation에서는 사건5키를 찾지 못함. 원본용 영어에는 이전 본문이 남음. 호환판 자체 언어 공급 계약을 유지하며 실제 활성 우선순위·UI 렌더는 미검증 |
| 과거 생성·새 lore·원장 | **changed / intentionally retained** | 두 출력만 새 소유자에 연결하고 이전38lock·고정 입력·무관 원장행 보존. 선행 계층의 성공 메시지를 새 UI 증거로 쓰지 않음 |
| 실제 UI·효과·저장 | **unresolved** | source 의미·조립과 별개. 새 문단의 줄바꿈·잘림·선택지 접근·최종 번역 공급자를 이번에 실행하지 않음. 효과/저장 코드 미변경이 모든 저장 호환의 보장은 아님 |

## 검증과 남은 범위

필수 정적 범위는 한 키/언어·4조각/2출력의 정확한 delta, KO 원문 보존·EN 의미 대응, 새 키/치환 토큰/색상/고정 함선 수의 부재, 나머지 본문·기여 주석·인코딩·조립, 후속 raw/historical/멱등성/미확인 변경 거부·원장, 이전38lock/capsule·100척·무관 runtime·기존 dirty 작업 보존이다. 실제 실행되지 않은 결과를 성공으로 기재하지 않는다.

| 층 | 이번 결과 |
|---|---|
| 영어 독립 의미 검토 | 확정문과 실제 편집 조각22행·출력25행 읽기 대조 완료. 장기 도입·10년/대량·협력·최근 개장/표준화·계속되는 비용 압박과 기존 비판 논조 보존. 원산지를 `parts made in Germany`로 정밀화했으며 고정 척수·조약/동맹·추가 게임 효과를 넣지 않음. 실제 UI는 별도 미검증 |
| 원본 출처 전환 | `source-state-transition.json`: **9/9 크기·SHA-256 동일**, 선택6입력 동일. 최초 `c196e24`+dirty9와 현재 `8847671` clean을 구분하고 같은 payload의 committed snapshot pin으로 전환 |
| 편집·조립·원장 적용 | `--apply-sources`로4조각 적용, 공통 `--write`: **227출력·12,609조각·2 regenerated**, 새 `--ledger-apply` 통과. 최초 원장 호출 순서 오류는 아래 이력과 구분 |
| 독립 소스 | `independent-lore-review.json`: **45 PASS / 0 FAIL**. 양 언어의 한 활성값만 변경·기존5문단/나머지 바이트/키/버전/순서·BOM/header·보호 토큰·줄끝·등록 조각 조립을 확인. 기여 주석을 제외한 비대상 바이트 보존. 자동 검사와 수동 의미 검토는 별도 층 |
| 독립 의미 검토 | `semantic-review.json`: **PASS**. 새 한국어 문단과 삽입된 영어를 독립 수동 재독해해 경쟁 배경·장기도입·10년/대량·협력·개장/표준화 완료·계속되는 비용 압박·원산지·고정 척수 부재를 확인. 자동 키워드/바이트 검사나 UI 관측으로 대체하지 않음 |
| 공개 후속·거부·원장 계약 | `lore-contract-fixtures.json`: **137 PASS / 0 FAIL**. 새 lore+기존7, 총8모듈의 한영 forward/historical/멱등성/미확인 바이트 거부·별칭·4조각 metadata·owner 주입, 원장 왕복/실제 December CLI wrapper/무관행 변조 거부. 출력/문단/토큰/pin metadata 변형·snapshot path escape·마지막 미확인 입력의6파일 preflight 쓰기0, 영어 정렬 출력/조각과의 비중첩을 확인 |
| 공통 조립·선행 CLI·공백 | `scoped-cli-checks.json`: **11 PASS / 0 FAIL**. production 동결 후 공통 `--check`227출력·12,609조각·0stale, native 원장 `--check --refactor-only`, 공백 검사, 새 lore/이전100척/December/영어 정렬의 raw+ledger 각2개, 총8개를 확인. native 전용 검사를 무관행의 전체 검증으로 확대하지 않음 |
| 외부 입력·설정·선행 작업 자료 | `external-preservation-review.json`: RT56 **28,862파일** 경로·크기·SHA 변경/추가/삭제0, 선택 RT56 manifest/시간/크기·기록된 설정/descriptor·활성 source cache·이전100척 외부 작업 폴더 동일. 전체 Workshop registry의 별도 drift는 아래에서 구분 |
| 전체 정적 전후 | 이번 `validation-before.log`·`.json`: **20 PASS / 0 WARNING / 88 ERROR** → `validation-after.log`·`.json`: **22 PASS / 0 WARNING / 88 ERROR**, 수정 후217.60초·exit1. `static-validation-comparison.json`에서 ERROR 원문 multiset 추가0/제거0, WARNING 동일, 기존 PASS 탈락0이며 lore raw/ledger gate2개만 PASS 추가. 이전100척 작업 수치의 재사용이 아니며 기존88오류를 해결한 것으로 표현하지 않음 |
| 최종 파일 범위·보존 | `final-scope-preservation-review.json`: **PASS**. 기존16변경·19추가(capsule16+새 기록1+도구/lock2), 삭제0·범위 밖0. 이전38lock·100척3runtime·이번 허용 범위 밖 기존 dirty17경로·캐시21파일·원본9파일/8847671 clean·호환판 HEAD 보존. 과거 capsule은 별도 전체 목록의 **1,196파일** 모두 대조 |
| 문서 연결·도표 유지 | `documentation-link-review.json`: 상대 링크319개·누락0, 관련 Mermaid6블록 동일. 문서 연결·편집 정본 보존의 확인이며 새 렌더·실제 UI 검증이 아님 |
| 로드·UI | 미실행. C0/C1·언어별 새 문단·줄바꿈·잘림·선택지·유효 정의 확인 대기 |
| 실행 효과·정상 진행·저장 | 이번에 실행하지 않음. 중점 보상·사건 효과·100척·저장 코드 변경 없음. 실제 효과·구저장/새 저장·장기AI·멀티플레이 검증으로 확대하지 않음 |

독립 소스45/0, 공개 계약137/0, CLI11/0, 전체 정적 전후는 서로 다른 확인 층이다. 공개 CLI 안의 raw/ledger 재확인을 새 기능 검증 개수로 합쳐 총합을 만들지 않는다.

과거 capsule의 이번 전체 수량은 **1,196파일**이다. 일반 `all-files` 목록의1,193은 nested `.agents`에 보관된 skill3개를 제외한 집계다. 별도 전체 목록과 전수 비교 predicate는 처음부터 이3개를 포함해 모두 대조했으며 독립 소스45/0의 검사 논리·결과는 같다. 초기 보고서 label1,193만 실제 전체1,196으로 정정하고 `history/independent-lore-before-count-label-correction.json`에 이전 보고서를 보존했다. `capsule-inventory-count-note.json`은 해당3개 경로·집계 차이·전수 대조 근거를 기록한다. 앞선100척 기록의 당시1,183 등 역사 수치는 이번 집계로 바꾸지 않는다.

최초 원장 검사는 공통 assembler가 아직 실행 중인 session임을 root가 놓치고 완료 전에 호출해 stale runtime을 거부했다. 해당 거부는 원장을 쓰지 않았으며 assembler 완료를 poll한 뒤 재호출해 통과했다. 이는 작업 호출 순서 오류로, 원본 서사·생산 조각·후속 도구의 소스 결함과 구분한다. 거부 검사를 느슨하게 하거나 stale 출력을 최종 결과로 쓰지 않았다.

최초 계약 helper는 `SyntaxError: unmatched ')'`로 검사 항목 실행 전에 중단됐다. `history/lore-contract-first-syntax-error.py`·`.json`에 그 이력을 보존하고 helper 괄호만 교정한 뒤137/0을 확인했다. 이 구문 실패를 실행된 assertion 실패나 생산 소스 결함으로 합산하지 않으며 교정 때문에 production을 변경하지 않았다.

전체 `appworkshop_394360.acf` 바이트 해시는 기준선과 달라 **registry drift**로 별도 남긴다. 선택 RT56의 manifest·시간·크기와28,862개 내용은 같으므로 이를 RT56 콘텐츠 업데이트나 이번 포트의 호스트 재생성으로 표현하지 않는다. 공유 registry 변화의 원인/다른 항목은 이번 내용 이식의 확인 범위 밖이며 registry 전체 바이트가 보존됐다고 주장하지 않는다.

D11/D26의 중점/사건 소비자→기존 키→별도 언어 공급자→표시 관계와 D08/D20/D22의 선택 입력·정확한 후속/역변환·원장 관계는 같다. 따라서 Mermaid 정본·항상 다크 SVG/PNG·갤러리·manifest는 **의도적 유지**하고 렌더하지 않는다. 구체 소유자와 실제 확인 한계만 [표시 안내](../architecture/presentation-assets.md), [생성 안내](../architecture/source-and-generation.md)에 연결한다.

기존 저장소 `tools/__pycache__/`의21파일·1,088,888바이트는 앞선 작업부터 남은 실행 캐시이며 외부 이관·정리가 미결이다. 이번 범위에서 이동·삭제하지 않는다. 새 테스트·진단·보존 사본은 위 외부 작업 폴더에 두며 소스 캐시·과거 캡슐과 혼용하지 않는다. Git·게임·사용자 설정·원본·Workshop·외부 영어 번역 저장소에 대한 변경·발행은 수행하지 않는다.
