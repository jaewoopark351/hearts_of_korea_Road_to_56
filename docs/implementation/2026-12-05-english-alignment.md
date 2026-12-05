# 2026-12-05 RT56 영어를 일반판 번역과 정렬

상태: **15파일·123값 반영 / 문장 대조·독립 현지화·생성/원장 검사 완료 / 전체 검사의 기존88오류 유지 / 이번 게임 UI 미실행**.

작업은 2026-12-05 시작했고 최종 대조는 **2026-12-06 (Asia/Seoul)**에 마쳤다. 파일명·유지 capsule의 날짜는 작업 시작 기준이다.

사용자가 RT56 번역 코드 수정도 허용하며 현재 일반판 영어와 맞추도록 요청했다. 기존 업데이트293키의 일치와 전체 영어의 일치는 다른 문제였다. 작업 시작 시 공통 영어2,943키 중2,795키만 같고148키는 달랐다. 이번에는 같은 한국어를 쓰는122차이값을 일반판 영어로 정렬하고, 한국어가 다른26키도 별도로 검토했다.

## 기준·원본과 범위

- 호환판: `feat/korean-focus-update-20260922`, HEAD `4578624bac41d8ae7db46aabb13e32ca5c38c27b` 및 기존 미커밋 구현.
- 영어 기준: `C:/hoi/Hearts of Korea English Translation Anime Modder's Edition`, HEAD `8f12d08001b99758dbb725fbf4476b6a61447909` 및 현재 미커밋 번역. 기준 영어는 이번 작업에서 변경하지 않는다.
- 한국어 donor: `C:/hoi/hearts_of_korea`, HEAD `c67b3f58ce03fd8a2b40b6a279efdb9fa568f71c` 및 현재 한국어. 읽기 전용으로 사용한다.
- 설치 RT56 manifest: `5733458096425594575`. 게임 metadata는 `Operation Postern v1.20.1.0.0fd1 (724a)`이며 실제 새 실행 결과가 아니다.
- 현재 활성 배열은 일반판 HoK→일반판 영어다. 이 작업에서 RT56 플레이셋으로 전환하거나 설정·등록·저장을 변경하지 않는다.

[현지화 스킬](../skills/hok-rt56-localisation-review/SKILL.md), [주 참조 스킬](../skills/hok-rt56-state-reference-review/SKILL.md), [변경 영향 절차](../HOK_CHANGE_COVERAGE_REVIEW.md)를 적용했다. 번역을 맞추면서 gameplay·키·주 ID·언어·의존성·로드 경로를 바꾸는 작업이 아니다.

## 처리 대장

| 대상 | 처리·근거 |
| --- | --- |
| 같은 원문122차이값 | **수정**: 일반판 영어를 그대로 채택. 산업/CNDP 사업·논리 지명, MIO, 소양강, 습격, 연구·핵, 민주 지원·정보국·산둥·병기창의 이름/설명/안내를 연결 사용처와 대조 |
| 항공 연구망1키 | **수정**: `Aerodynamics and Avionics Facility`와 분야명을 일반판 및 실제 영어 게임 용례에 맞춤. 일반판 `$STATE_1029$` 대신 기존 RT56 `$STATE_1144$` 유지 |
| 만주 후속24설명 | **의도적 유지**: 공통 서술은 일반판과 이미 같음. RT56의2주/8주 대상과 전지역 소유·완전통제 안내 보존 |
| 라그나로크1설명 | **의도적 유지**: RT56에 없는 일반판 옵션 안내를 넣지 않음. 전쟁·날짜·노선 조건 보존 |
| 별도 키의 state8·VP12 | **의도적 유지**: 승인된 ID 대응으로 비교하면 이름이 이미 같음. 일반판 숫자 키를 가져오지 않음 |
| RT56 전용32영어키·일반판 전용268영어키 | **제외/유지**: 기존 RT56 전용 키 유지, 일반판 전용 키는 추가하지 않음. 한국어 전용1,304키의 기존 구성도 변경하지 않음 |
| 양쪽에 이미 같은 방향식 도 이름2키 | **의도적 유지**: `kor_events.2.d`의 `North Gyeongsang`, `KOR_develop_unsan_gold_mine_desc`의 `North Pyeongan`은 양쪽 공통 기존 표현. 지리 혼동이 없으며 이번 RT56 불일치에 포함하지 않음 |
| 실제 활성 override·로드·UI | **미확인**: 설치 RT56 영어에서 수정 대상123키의 다른 provider는0개지만 실제 로드 우선순위를 뜻하지 않음. 새 게임은 실행하지 않음 |

전체 키·판별 원문·이전/채택 영어·사용처·기술 토큰·판단은 외부 `comparison-before.json`, `same-source-semantic-review.json`, `variant-review.json`, `expected-alignment.json`에 남긴다. 전122키에 의미·수치·조건 충돌을 발견하지 못했고,26판별키도 보호 토큰을 대조했다.

## 생성 소유권·출처

[새 생성기](../../tools/english_alignment.py), [새 잠금](../../tools/hok_english_alignment_lock.json), [유지 입력 capsule](../upstream/hok-english-alignment-20261205/README.md)으로 정확한 이전→최종 바이트를 재현한다. 이전 영어 이식·용어·콘텐츠·ideological/사진 lock과 capsule, runtime manifest의 과거 baseline을 보존한다. 출력만 직접 바꾼 수리가 아니다.

조립 대상10영어출력의21조각은 기존 편집 원본에서 반영하고 `build_runtime.py`로 조립한다. state split·research network·Chinese government·democratic arsenal·resource prospecting5영어파일은 같은 정렬 계층의 직접 출력이다. 생성 파일의 키·순서·버전·BOM·줄끝·기여 주석을 유지하며 코드에 후속 이유를 남긴다. 통합 원장의15행은 원래 저작·분류·출처를 유지하고 새 영어 해시·근거를 기록한다.

D08/D20/D22 및 D11/D12/D26의 일반 관계는 그대로다. 이번 구체 후속 담당과 출처는 구조 설명·편집 안내에 추가하고 Mermaid 정본·다크 이미지·갤러리는 불필요하게 재생성하지 않는다.

## 검증

| 확인 | 실제 결과 |
| --- | --- |
| 독립 영어 비교 | **2,917개 동일원문 공통키의 영어가 모두 일치**. 전체 공통2,943키에서 남은26차이는 검토한 RT56 판별키뿐 |
| 수정 바이트 | **15파일·123값만** 독립 예상값과 일치. 해당 파일 비대상 바이트·키/버전/순서·BOM·줄끝 보존. 나머지92현지화파일 바이트 동일 |
| 영어 전체 | 53파일·2,975고유키·2,988정의. 기존 장비13중복 유지. 문법·인코딩·한글 잔존 오류0, 수정123키의 원문 보호 토큰·동적 대괄호 차이0 |
| 생성·원장 | 최종 `english_alignment --check/--ledger-check`, ideological·December 양 검사와 native `--refactor-only` 통과. `build_runtime --check`: **227출력·12,609조각·0 stale**. 메모리 계약 fixture **160 PASS /0 FAIL**, 마지막 교정 후 최종 독립 메모리 QA **184 PASS /0 FAIL**, 원장1,626행 중15행의 `output_sha256`·`reason`만 변경. source-index15행과 module-index 현재 지문, 기존 lock33개·baseline 보존 확인 |
| 전체 정적 | **12 PASS /0 WARNING /88 ERROR →14 PASS /0 WARNING /88 ERROR**, 두 실행 모두 exit1. 실제 ERROR 메시지 multiset 동일·추가0/제거0. 새 정렬 gate2개가 통과했으며 전체 통과로 표현하지 않음 |
| 기존 gate 차단 | 기존 English import·democratic·terminology·split/content/features 일부 검사는 RT56 `r56_vechicles.txt`, launcher metadata 등 과거 source/schema pin과 현 설치 차이에서 차단. 핀을 완화하지 않았고 새 영어 불일치로 분류하지 않음. 실행별 `checks/` 로그와 전체 전후 비교로 구별 |
| 실제 UI·효과·저장 | 이번에 실행하지 않음. 번역 바이트 일치와 소스 검사로 실제 표시·잘림·동적 치환·실행·구저장/DLC/멀티플레이를 보증하지 않음 |

마지막 독립 QA에서 원장 쓰기 경로도 기존 `output_path` 검사를 사용하도록 한 줄 교정했다. 최초 **183 PASS /1 FAIL**은 `history/tooling-review-before-ledger-link-fix-184.json`에 보존했고, 같은184항목 재실행은 모두 통과했다. 실제 링크 생성·production 변조 시험은 하지 않았다. 전체14/88 검사는 이 마지막 한 줄 교정 전 결과이며, 이후 최종 코드의 정렬 `--check`·`--ledger-check`와 독립184검사를 확인했다. 번역·runtime·과거 lock은 이 보완에서 바뀌지 않았고 전체 검사를 다시 실행한 것으로 쓰지 않는다.

근거는 `C:/hoi/test/hok-rt56-english-alignment-20261205/`에 둔다. `before.json`은 기존 dirty 작업·전체 파일·영어 기준·donor와 설정 metadata 지문, `independent-localisation-validation.json`은 독립 바이트/키/토큰 확인, `provider-review.json`은 실제 설치 영어 provider 검색이다. `generation-and-provenance-review.json`, `alignment-contract-fixtures.json`, `tooling-review.json`은 생성/메모리 검토, `validation-before.log`·`validation-after.log`·`static-validation-comparison.json`은 전체 검사 전후 비교다. `preservation-report.json`에서 일반판 번역 폴더 전체·donor현지화·기록한 설정/등록/Workshop metadata의 시작 지문 유지, 의도한 영어/조각 밖 runtime 변경0과 파일 삭제0을 확인했다.

기존 `tools/__pycache__/`21파일·1,088,888바이트는 정리 미결로 유지한다. 이번 일회성 검사 코드·임시 모드·계측을 production에 넣지 않는다. 일반판 번역·한국어·gameplay·지도·이미지·descriptor·의존성·사용자 설정과 과거 입력 핀은 보존한다. 커밋·푸시·업로드는 하지 않는다.
