# 공산주의·파시즘 중점 보상과 문구 구현 기록

작성: **2026-12-05 (Asia/Seoul)**. 상태: **요청한 보상·이름·설명·영문 반영 / 정적 검사·ordinary 70·직접 II 76통과 / 대표 한국어·영문 UI·정상 완료 확인 / 새 저장 보존 확인(시험 event 이력 경고 제한) / 설정 복원·정리 완료**.

최초 요청은 설명, 다음 요청은 문서화였으며 그 단계에서는 게임 파일을 수정하지 않았다. 이후 사용자가 구현을 승인하여 [통합 계획](../HOK_KOREAN_COMMUNIST_FASCIST_REWARD_PROSE_PLAN.md)의 최신 지정값과 문체를 적용했다. 아래 적용값은 앞선 어시스턴트 제안이 아니라 사용자 지정값이다. 초기 정치력 150→250·명부 인력 75,000·징병 비율 +1~2%p 초안은 적용하지 않았다.

이 기록은 소스 구현과 실제 확보한 증거를 구분한다. 최초 진단 오류·수정 진단의 실패와 후속 통제 결과를 덮어쓰지 않는다. 아래 각 검증 층의 결과만 해당 조건에서 확인한 사실이며 전체 모드·모든 저장·장기 균형의 검증을 뜻하지 않는다.

## 기준선과 작업 범위

| 항목 | 기준·역할 |
|---|---|
| 본체 소스 | `C:/hoi/hearts_of_korea`, branch `feat/korean-focus-expansion-ai`, HEAD `c67b3f58ce03fd8a2b40b6a279efdb9fa568f71c` |
| 구현 시작 시 기존 변경 | 앞선 README·기존 보상 계획·기존 설명 계획의 수정 3개와 통합 계획의 미추적 파일. 해당 문서 작업을 보존하고 구현을 이어 감 |
| 외부 영문 번역 | `C:/hoi/Hearts of Korea English Translation Anime Modder's Edition`, branch `main`, 기준 HEAD `8f12d08001b99758dbb725fbf4476b6a61447909`. 번역 작업 시작 때는 깨끗한 작업 트리 |
| 설치 원본 | `C:/Program Files (x86)/Steam/steamapps/common/Hearts of Iron IV`, `Operation Postern v1.20.1.0.0fd1`. launcher의 `(724a)` 표기와 실제 실행의 모드 포함 checksum을 구분 |
| HOK 선언 | `supported_version="1.19.*"` 유지. 실제 설치본을 읽거나 실행했다는 사실로 지원 선언·Workshop metadata를 바꾸지 않음 |
| 실제 user-data | `C:/Users/jaewo/OneDrive/문서/Paradox Interactive/Hearts of Iron IV` |
| 원래 선택·언어 | HOK → 외부 English Translation, `settings.txt`·`pdx_settings.txt`의 `l_english`. `disabled_dlcs=[]`와 각 실행에서 기록하는 실제 DLC 수는 별도 근거 |
| 원작·배포 | 원작 Workshop `2898629778`과 설치 원본은 읽기 전용. 원작자 기여·기존 ID·출처를 보존하며 커밋·푸시·패키징·업로드는 수행하지 않음 |

효과 수정은 중점 완료 보상 5개, 기존 정신 4개, 새 독립 정신 4개에 한정했다. 두 정치 노선의 이름·설명과 연결 정신·결정·범주 및 영문 번역을 함께 정리했다. 지도·징병법·기간·선행·좌표·배타 조건·AI·기존 연구·생산·안정도·사업 비용과 해금은 지정 변경 외에 유지한다.

## 반영한 보상

| 기존 중점 ID / 현재 표시 이름 | 적용한 변경 | 보존한 다른 효과·편집 입력 |
|---|---|---|
| `HOK_KOR_yeo_worker_peasant_congress` / 노동자와 농민이여, 단결하라! | 일시 정치력 150 제거, 독립 정신으로 일일 +1.5 | 안정도 +10%p. [352 보상](../../src/runtime/common/national_focus/korea/352_focus_HOK_KOR_yeo_worker_peasant_congress/07_completion_reward.part) |
| `HOK_KOR_yeo_joint_service_accounts` / 인민 앞에 공개하라! | 일시 정치력 150 제거, 별도 독립 정신으로 일일 +1.5 | 후속 내정 범주·순회 기술교육·농촌 기반시설 사업 해금. [364 보상](../../src/runtime/common/national_focus/korea/364_focus_HOK_KOR_yeo_joint_service_accounts/07_completion_reward.part) |
| `HOK_KOR_pak_capacity_reviews` / 계획을 현실로! | 일시 정치력 150 제거, 독립 정신으로 일일 +0.5 | 물자 배정·생산계획 전환 지원 해금. [359 보상](../../src/runtime/common/national_focus/korea/359_focus_HOK_KOR_pak_capacity_reviews/07_completion_reward.part) |
| `HOK_KOR_pak_planning_secretariat` / 당의 의지를 국가의 힘으로 | 일시 정치력 150 제거, 별도 독립 정신으로 일일 +0.5 | 진행·지도자 조건. [366 보상](../../src/runtime/common/national_focus/korea/366_focus_HOK_KOR_pak_planning_secretariat/07_completion_reward.part) |
| `HOK_KOR_nrsc_manpower_register` / 병역 통지서 발부 | 인력 25,000→최종 175,000, 정치력 100 제거 | 기존 진행 조건. [378 보상](../../src/runtime/common/national_focus/korea/378_focus_HOK_KOR_nrsc_manpower_register/07_completion_reward.part) |

새 정신의 소스와 부여 관계는 다음과 같다. 같은 정신의 중복 부여를 누적 보상으로 가정하지 않고 **서로 다른 4개 정의**를 만들었다.

| 부여 중점 | 독립 정신 ID / 표시 이름 | 고정 일일 정치력·정의 |
|---|---|---|
| 노농 협의대회 | `HOK_KOR_yeo_worker_peasant_mandate` / 노농대표의 위임 | +1.5, [001 정의](../../common/ideas/HOK_KOR_political_mobilization__001_HOK_KOR_yeo_worker_peasant_mandate.txt) |
| 공동업무 회계 공개 | `HOK_KOR_yeo_cooperative_confidence` / 조합연대의 신임 | +1.5, [002 정의](../../common/ideas/HOK_KOR_political_mobilization__002_HOK_KOR_yeo_cooperative_confidence.txt) |
| 생산능력 정기점검 | `HOK_KOR_pak_production_mobilization` / 생산전선의 동원력 | +0.5, [003 정의](../../common/ideas/HOK_KOR_political_mobilization__003_HOK_KOR_pak_production_mobilization.txt) |
| 국가계획 사무국 | `HOK_KOR_pak_central_plan_authority` / 중앙계획의 집행력 | +0.5, [004 정의](../../common/ideas/HOK_KOR_political_mobilization__004_HOK_KOR_pak_central_plan_authority.txt) |

네 정신은 `original_tag = KOR`, 내전 허용, 임의 수동 제거 불가, 공산정부 상실 시 취소를 기존 공산 정책과 맞췄다. 기존 공산 정신 아이콘을 재사용하여 새 이미지를 제작하지 않았다. 별도 I·II 단계가 아니며, 두 여운형 정신 또는 두 박헌영 정신은 함께 보유한다. 기존 중점 완료 이력에 따라 새 정신을 자동 소급 지급하거나 정권 복귀 때 복원하는 콜백·마이그레이션은 추가하지 않았다.

| 기존 정신 | 추가한 사용자 지정 보상 | 유지한 효과 |
|---|---|---|
| [계획행정 I](../../common/ideas/HOK_KOR_communist_development__003_HOK_KOR_pak_planning_administration_1.txt) | 일일 정치력 +0.5 | 전환 효율 유지 +15% |
| [계획행정 II](../../common/ideas/HOK_KOR_communist_development__004_HOK_KOR_pak_planning_administration_2.txt) | 일일 정치력 최종 +1.0 | 기본 생산효율 +10%p·전환 효율 유지 +25% |
| [병역행정 체계 I](../../common/ideas/HOK_KOR_fascist_mobilization__001_HOK_KOR_nrsc_manpower_administration_1.txt) | 징병 가능 인구 +5%p | 인구 계수 +20%·동원 속도 +20% |
| [병역행정 체계 II](../../common/ideas/HOK_KOR_fascist_mobilization__002_HOK_KOR_nrsc_manpower_administration_2.txt) | 추가 징병 가능 인구 최종 +10%p | 인구 계수 +30%·동원 속도 +30% |

계획행정과 병역행정의 I→II 교체 및 I 미보유 시 II 직접 지급은 기존 보상 경로를 유지한다. 두 단계를 합산해 정치력 +1.5/일 또는 징병 비율 +15%p로 계산하지 않는다. 별도 필수인력 정신의 생산효율 증가 +15%, 산업 연구 150% 1회도 유지한다.

정치력은 `political_power_gain`의 고정 일일값이다. 인력 즉시 지급, 기본 징병 비율, 상대 계수, 동원 속도를 구분하며 실제 최종 인원은 징병법·핵심 인구·농업사회·다른 보정과 동원 진행에 따라 달라진다. 기존 여운형 선택 정책을 함께 보유했을 때의 부분 합은 공동구매 선택 +4.25/일, 지역금융 선택 +4.95/일이며 두 배타 대안은 함께 합산하지 않는다. 박헌영의 두 신규 정신과 계획행정 II의 새 정치력 부분 합은 최종 +2.0/일이다. 기본 수입·지도자·다른 법률과 정신까지 포함한 국가 최종 수입을 뜻하지 않는다.

## 이름·설명과 언어별 표시

공산주의는 혁명가의 선언·노농 연대·계급 해방·당과 생산전선의 집행력을, 파시즘은 단일한 국가 의지·국가재건·조국의 부름·새 질서를 드러내는 연설풍으로 바꿨다. 병역 분야는 통지서·소집령·입영일을 구체적으로 쓰고, 전체 노선을 하나의 병무청 농담으로 통일하지 않았다. 여운형의 참여·협동과 박헌영의 중앙계획·당 지도를 구분했다. 기존의 좋은 선언과 독일/일본 협력 갈림도 보존했다.

| 작업 단위 | 반영·근거 |
|---|---|
| 공산 기존 표시값 | **131키 변경**. 원본 공산 가지와 경제·통치·개발 모듈의 중점명·설명, 연결 정신·결정·범주와 수기 연구 이름. 독립 정신 8키는 별도 집계 |
| 파시즘 기존 표시값 | **130키 변경**. 원본 파시즘 가지와 조달·참모·동원·후속 모듈. 이름 공유·연구 이름 재사용과 보존 안내를 함께 대조 |
| 신규 정신 | [Korean](../../localisation/korean/HOK_KOR_political_mobilization_l_korean.yml)·[English](../../localisation/english/HOK_KOR_political_mobilization_l_english.yml)에 **이름·설명 8키** 추가. 본체 두 채널은 같은 한국어 본문 |
| 편집·조립 | `src/runtime/presentation/localisation/shared/`의 해당 가지·모듈 조각과 대응 locale별 기여 주석을 편집하고 기존 출력 경로로 조립. 새 정신 현지화 쌍은 직접 유지 파일 |
| 키·저장·룰 보존 | 기존 focus·idea·현지화 키·GFX ID와 완료 이력을 유지. 결정·정신의 별도 비용·기간·취소·환급·교체·제거 문단, 치환·아이콘 토큰을 보존 |

위 수량은 **키 값 변경량**이며 중점 개수·물리 파일 수·실행 검사 수가 아니다. 원본·출력과 두 언어 채널을 중복 합산하지 않는다. 잠정 현지화 수집 112개와 실제 등록 대장을 구분했다. 공산 담당은 56개 등록 중점의 수정·유지를 기록했으며 이름과 설명을 모두 바꿨다고 일괄 계산하지 않았다.

`KOR_armed_forces_intelligence_command`의 중점·국민정신 공유 이름은 유지했다. `add_tech_bonus`의 이름으로 재사용되는 중점 키와 별도 전자공학 연구 이름은 관련 소비자까지 추적했다. 상세 처리 대장과 전후 바이트는 아래 외부 자료에서 찾는다.

외부 영문 번역은 위 별도 저장소의 `localisation/english/`에서 동기화했다. 기존 공통 `korea_focus_l_english.yml` 93키, 공산 3개 모듈 87키, 파시즘 4개 모듈 81키와 새 정신 8키를 반영했다. 기존 8파일 수정·신규 1파일이며, 본체 두 채널에 실제 영어를 섞지 않았다. 영문 자체의 문장·영국식 철자·제도 의미와 제거 규칙을 읽어 대조했다. **정적 대응은 실제 영어 화면·최종 override·잘림 검증과 별개다.**

## 정적 검사와 엔진 진단의 구분

| 단계 | 현재까지의 결과·한계 |
|---|---|
| 런타임 조립 | root가 기존 조립기로 **174출력·12,618조각, 0 stale**를 확인. 입력과 출력 일치는 엔진 실행 증거가 아님 |
| 통합 소스 검사 | `source-validation.json`: **2,115 PASS / 0 FAIL**. 수집된 중점 정의 475개의 ID·순서와 지정 5개 보상 외 ordered token 보존, 기존 정신 4개 추가 수정치·새 정신 4개, 스프라이트·수명·고유성, 대상 현지화 9쌍의 BOM·헤더·본문 대응·키 문법을 확인 |
| 분야별 현지화 검토 | 공산·파시즘 대장과 외부 번역 보존 기록을 별도 유지. 키·토큰·원문 바이트·운영 안내 보존이며 실제 UI·효과 증거가 아님 |
| 최초 ordinary, PID 21568 | 외부 진단의 `stability < 0.85`가 국가 trigger로 불법임을 엔진이 보고. 공산 보상 일부 값이 정상이어도 **전체 통과 아님**. 프로덕션 결함으로 분류하지 않음 |
| 수정 r2 ordinary, PID 24264 | **70 PASS / 0 FAIL**. `r2-has-stability-trigger` manifest의 예상 70키와 실제 고유 PASS 70개 일치, 누락·추가·중복 0, BEGIN·END 각 1회. 1936.1.1.12→1936.1.3.11의 합성 강제 보상·I→II·정부 상실 제거 확인이며 UI·정상 35일·저장 검증은 아님. 진단 관련 오류·불법 `stability` trigger 재발 0. 캡처 `text.log`에 신규 정신 8키 언급 0. `runtime-results/ordinary-r2/assertion-readback.json`에 로그 해시·대조를 보존. 보관 baseline 대비 추가된 현지화 충돌·`map/buildings.txt:66858` 메시지는 과거 기록에도 있어 새 보상 결함으로 귀속하지 않으며 별도 판정 대상으로 유지 |
| direct-tier-ii r2, PID 11352 | **75 PASS / 1 FAIL**. 예상 76개 모두 한 번씩 관측, BEGIN·END 각 1회. 실패는 기존 안정도 +0.10 기대에 실제 +0.05. 초기 안정도를 고정하지 않은 외부 fixture를 보완하며 생산 보상 `add_stability = 0.10`은 그대로 보존. `runtime-results/direct-tier-ii/assertion-readback.json`에 실패 원본을 보존 |
| direct-tier-ii r3, PID 21652 | **76 PASS / 0 FAIL**. 기대 목록·순서 일치, 누락·추가·중복 0, BEGIN·END 각 1회. 안정도 절대값 0.3875→0.4875·보정 −0.15로 기존 +0.10 보상 확인. r2의 당시 +0.05가 나온 정확한 clamp 상태를 재현·확정했다고 하지 않음. `runtime-results/direct-tier-ii-r3/assertion-readback.json`에 독립 대조·해시 보존 |
| 실제 한국어 UI·대표 중점 정상 진행, PID 17140 | 외부 선행 해금만 사용한 새 한국 게임에서 「노동자와 농민이여, 단결하라!」를 UI로 직접 시작·기간 진행·완료. 화면의 35일·일일 +1.50·안정도 +10%p와 새 정신의 이름·설명·제거 안내를 확인. DAY36 관측에서 완료·정신 보유 및 고정 일일값 증가 +1.5. 정치 입구의 자연 진행 검증이 아니며 시작 전 쌓인 미사용 중점 진행분도 포함 |
| 실제 영문 UI·대표 파시즘 중점 | HOK→실제 외부 번역→외부 선행 seed의 3개 구성으로 「Issue Call-up Notices」의 35일·인력 +175000·정치력 지급 없음과 군복무 통지서·입영일 설명을 확인. 일시 정지한 1936.1.1.12에 UI로 시작하여 정상 완료 팝업까지 확인. DAY36 1936.2.6.12에 완료·인력 증가 175.292천을 관측. 이 증가는 자연 증가를 포함하며 즉시 175,000의 정확 검사는 별도 강제 보상 진단을 따름 |
| 새 저장 재로드·기간 진행 | 새 PID 10516, 실제 HOK+영문 2개·checksum `834b`·DLC38에서 첫 시험 저장의 1936.2.22.9를 불러와 신규 정신·영문 이름/설명·일일 +1.50·제거 안내를 확인. 9일16시간 뒤 1936.3.3.1에 다른 고유 이름으로 재저장. 독립 판독에서 KOR 완료 이력14개·새 정신1개·정신 목록·공산정부·표식·변수 보존 비교 모두 true, 실패0. 다만 seed를 제거한 실행에서 저장 내 진단 event 참조 3개가 malformed-token 경고를 냈으므로 **진단 참조 없는 깨끗한 저장의 왕복으로 확대하지 않음** |
| 기존 저장·장기 균형·DLC/멀티플레이 | **미검증**. 이번 새 합성 선행 저장의 결과를 기변경 저장 호환성으로 사용하지 않음. 기완료 구저장에 새 정신이나 변경한 일회 보상을 자동 소급하는 설계는 없음 |
| 설정 복원·프로세스/Steam 정리 | **완료**. 종료 후 설정·pointer 8개 원본 바이트 일치, 기존 저장209개의 크기·수정시각 변경0. 이번 고유 시험 저장2개만 새로 남음. task-owned HOI4·Steam 없음, task-owned debug Notepad12개만 종료하고 기존 Notepad PID7124 보존 |

외부 진단은 기존 실제 보상을 `complete_national_focus`로 실행한다. 설정 단계 뒤 별도 event에서 기준값을 잡고 일시 정치력 0, 독립 일일 정치력, 안정도 +10%p, `manpower_k`의 175 증가, I→II·I 부재 직접 지급, 기존 생산·필수인력과 연구 범주를 측정한다. `manpower_k`는 천 단위이며 값 175가 인력 175,000에 대응한다. 정부 상실 제거를 보려면 하루씩 두 차례 진행해야 한다.

수정 r2의 기대 검사는 ordinary 70개, direct-tier-ii 76개이며 각각 실제 70/0과 75/1로 구분한다. 후속 r3는 설치 바닐라 `events/BFTB_Greece.txt:3648`의 국가 event 선례에 따라 `set_stability = 0.50`으로 초기값을 고정하고 trigger와 snapshot 양쪽의 하한·상한 및 전후 절대값을 기록하여 실제 76/0을 확인했다. r2 builder·두 event·manifest·README는 `validation-prep/history/r2-additive-stability/`에 해시 사본으로 보존했다. 기대 항목 수는 바꾸지 않았다. 두 공산 지도자 보상 계열을 한 진단에서 함께 강제 지급한 +5.0 부분 합은 정상 선택 가능한 경로의 보상이 아니다. 연구 범주 존재는 연구 배율·횟수·실제 소모의 실행 증거로 확대하지 않는다.

## 자료 위치와 출처

| 위치 | 원본·사본·용도 |
|---|---|
| `C:/hoi/test/ideological-focus-20261205-01/` | 이번 본체 구현·소스 검사·런타임 증거의 외부 작업 루트 |
| 위 `baseline/`, `reward-source-changes.json` | 구현 전 중점 출력·설정 사본, 보상 입력과 정신의 전후 SHA-256. 실제 작업 소스는 저장소이며 사본을 편집 원본으로 되돌리지 않음 |
| 위 `communist/`, `fascist/` | 원본 조각 사본·변경 키·중점 등록/이름/설명 처리·연구 이름 소비자·운영 안내 보존 대장. 공산 `review-record.md`·`key-coverage.json`, 파시즘 `coverage-ledger.json`·`validation-report.json` 등 |
| 위 `source-validation.json`, `check_source.py` | 현재 통합 소스 검사 결과와 실행한 외부 검사 helper. 프로덕션 런타임에 포함하지 않음 |
| 위 `validation-prep/` | `build_probe.py`, `probe_manifest.json`, 두 외부 모드와 외부 launcher descriptor. 프로덕션과 user-data에 진단 스크립트·새 launcher pointer를 만들지 않음 |
| 위 `validation-prep/history/initial-invalid-stability-trigger/` | 최초 불법 trigger를 포함한 builder·두 event 파일·manifest의 해시 동일 보존 사본. 수정 이력이며 다시 실행할 대상이 아님 |
| 위 `runtime-results/ordinary-initial-fixture/` | 최초 실행 로그 사본. 최초 오류를 수정 후 결과로 덮어쓰지 않음 |
| 위 `runtime-results/ordinary-r2/`, `direct-tier-ii/`, `direct-tier-ii-r3/` | 실제70/0·75/1·76/0의 별도 로그와 각 독립 assertion 대조. r2 실패를 r3 통과로 덮어쓰지 않음 |
| 위 `normal-progress/yeo/`, `normal-progress/fascist/` | 시작 선행만 합성 해금한 외부 모드·준비 근거. 대상 완료·보상은 UI 정상 진행으로 실행했고 DAY36 event는 관측만 함 |
| 위 `saves/`, `ui-evidence/`, `log-review/` | 게임 생성 저장의 증거 사본·독립 판독, 실제 관측 화면, 정규화별 오류·출처 비교. 프로덕션이나 배포 입력이 아님 |
| 위 `runtime_control.py`, `runtime-config-before/`, `profile-before.json`, `existing-saves-before.json` | 설정·선택·런처 pointer의 원래 바이트와 저장 목록, 실행·수집·복원 절차. 새 저장 생성과 기존 저장 보존을 따로 확인할 근거 |
| `C:/hoi/test/hok-english-translation-anime/ideological-focus-20261205-01/` | 외부 영문 동기화의 별도 작업 루트. `communist/`, `fascist/`, `root/`에 원문 사본·문안 대응·검토·전후 해시를 유지 |
| 위 `root/shared-focus-translation-review.json`, `new-spirit-translation-review.json` | 공통 파일 93키 및 신규 정신 문안 대조. 공산 `final-preservation-summary.json`, 파시즘 `validation-report.json`과 구분 |

실제 게임이 만든 로그·저장 원본은 user-data에 남기고 필요한 증거 사본은 위 외부 작업 루트로 복사한다. 이번 런타임 helper는 기존 `mod/Hearts of Korea English Translation Anime Modder's Edition.mod`의 path·표시 이름을 **시험 중에만 외부 overlay로 바꾸는 방식**을 사용했다. 새 시험 pointer를 user-data에 만들지 않았다. 원래 HOK·영문 번역 pointer를 포함한 7개 파일의 원래 바이트를 보존하며 최종 종료 뒤 복원·확인 결과는 별도 기록한다. `pdx_settings.txt`가 실제 파일이며 `pdx_settings.json`으로 가정하지 않는다.

영문 정상 진행에서는 실제 번역을 함께 로드하기 위해 기존 비활성 `mod/Hearts of Korea anime.mod`를 추가로 원본 백업한 뒤 **외부 선행 seed만 가리키는 임시 pointer**로 사용한다. 원래 anime 콘텐츠는 이 시험에서 켜지 않는다. `additional-pointer-before.json`과 `runtime-config-before/mod/Hearts of Korea anime.mod`가 추가 원본·해시이며 복원 대상은 총 8파일로 늘었다. 실제 3개 구성은 `runtime-profile-normal-fascist-english.json`에 기록한다.

한국어 정상 완료의 화면 사본은 `ui-evidence/yeo-korean-focus-before.png`, `yeo-korean-normal-completion.png`, `yeo-korean-spirit.png`이며 영문 화면은 `fascist-english-focus-before.png`, `fascist-english-normal-completion.png`, `yeo-english-clean-reload-spirit.png`다. 화면을 실제 관측한 뒤 증거 용도로 외부 저장했다. debug 실행의 명시 ID 표시는 debug UI이며 최종 no-debug의 영문 정신 화면에는 나타나지 않았다. 모든 변경 문안의 화면을 전수 검수한 것은 아니다.

첫 새 저장은 user-data의 `save games/KOR_1936_02_22_09_temp.hoi4`이며 생성 전 원래 이름과 `_temp` 이름 모두 없음을 확인했다. `saves/normal-yeo-first.hoi4`는 SHA-256 동일한 71,430,015바이트 증거 사본이다. `normal-yeo-first-readback.json`의 KOR 완료 이력14개(합성 선행13+정상 대상1), 공산정부·새 정신·표식·변수와 원시값을 재로드 기준으로 삼았다. 재시작 후 재저장 원본은 `KOR_1936_03_03_01_temp.hoi4`, 외부 사본은 `saves/normal-yeo-clean-english-resave.hoi4`다. 역시 생성 전 두 이름 모두 없음을 확인했다. 원래 이름으로의 rename 실패와 `_temp` 보존은 기존 저장 환경 경고와 구분하며 두 파일을 임의 rename·수정하지 않았다.

`saves/normal-yeo-clean-english-resave-readback.json`은 두 번째 원본·사본71,434,570바이트의 해시 일치와 첫 저장 원본·사본 미변경을 확인한다. KOR의 완료 이력14개 순서·대상 완료1회·신규 정신 보유1회·정신 목록·공산정부·lifecycle 표식2개·baseline 변수4개를 보존했다. 원시 정치력은39.6585→59.59575이며 경과시간의 총 변화로 기록한다. 저장에 국가 aggregate modifier 필드가 직접 있지는 않아 정신 보유·소스 +1.5·실행 delta +1.5·재로드 UI +1.50을 각각의 근거로 구분한다.

최종 로그는 `runtime-results/clean-english-reload-final/`에 보존했다. 활성 모드는 실제 HOK와 외부 번역 2개이며 외부 seed·probe는 비활성이다. 하지만 첫 시험 저장의 `fired_event_names`에 남은 `HOK_IDEOLOGY_NORMAL.1/.2/.3` 이력이 로드 시 정의 부재에 따른 malformed-token 경고를 냈다. 해당 저장의 `pending_events`는 비어 있어 미실행 대기 event 경고로 해석하지 않는다. 경고의 물리 주소·3개 ID와 외부 fixture 정의의 대응을 확인했으며 새 프로덕션 정신 ID의 파싱 실패와 구분한다. 이 결과는 **진단 모드를 제거한 실행에서 새 정신이 보존됐다는 제한된 저장 증거**다. 기존 저장이나 진단 이력이 없는 저장의 무경고 호환성을 입증하지 않는다.

로그 비교는 `log-review/review.md`, `normalised-log-comparison.json`, `summary.json`에 있다. 기존 함장 현지화13키·26레코드 충돌, `map/buildings.txt:66858`, descriptor와 루마니아 훈장 경고를 보존했다. 루마니아 문제는 HOK의 동명 scripted-trigger override에서 현행 정의가 빠진 기존 결함일 가능성이 강하며 바닐라 단독 오류로 단정하지 않는다. 이번 보상 변경에서 수리하지 않았다. 새 보상 ID·신규 정신8키에 대한 별도 파싱·현지화 충돌 오류는 확인되지 않았다.

최종 no-debug 실행은 error.log 비공백24행·구조 레코드22개다. 기존 descriptor7·루마니아10, 시험 event 이력 block1(3행·3ID), 저장/continue 이름 변경2·종료 random 이름 변경2로 구분한다. text.log와 system_debug.log는0바이트였으나 debug에서 관측한 기존 현지화·지도 경고가 수리됐다는 뜻으로 쓰지 않는다. active probe0과 저장 이력의 fixture 참조3개를 별도 집계한다.

설정 최종 복원은 `restoration.json`, 프로세스 정리는 `processes-final.json`과 `task-debug-notepad-before-cleanup.json`·`task-debug-notepad-after-cleanup.json`이 근거다. 최초 실패 실행 PID21568은 정상 종료 요청이 이뤄지지 않아 해당 task-owned 실행만 종료했고 이후 실행은 창 닫기 후 프로세스 종료를 확인했다. debug 실행이 만든 자식 Notepad12개는 parent PID와 실행 경로를 확인하여 종료했다. 원래 사용자 Notepad와 기존 저장은 종료·덮어쓰기·삭제하지 않았다.

과거 F3 helper는 읽기 참고만 했다. 실제 찾은 경로는 `C:/hoi/test/archive-local-artifacts-20261105/original/.local-artifacts/korean-focus-expansion/fascist-mobilization-20260922/`의 `build-runtime-fixtures.py`, `run-rewards.ps1`, `visual-compaction/run-visual.ps1`이다. [개발 자료 보관 안내](../HOK_DEVELOPMENT_ARTIFACT_ARCHIVE.md)의 20261106 경로는 이번 읽기 시점에 확인되지 않아 **현재 발견 위치와 안내의 불일치**를 남긴다. 이는 보관 이력 전체를 재검증하거나 옛 문서를 일괄 수정했다는 뜻이 아니다. 과거 helper의 저장소 출력·진단 주입·모드/저장 수 고정 가정은 재사용하지 않고 새 외부 probe를 작성했다.

## 유지 관계와 남은 작업

기존 대표 도표는 이미 중점→국민정신 부여·교체와 현지화/자산 표시 관계를 설명한다. 새 정신 4개의 구체적 ID·부여 출처는 위 표에 기록하며, 대표 관계·선행·배치·데이터 경로는 바뀌지 않아 도표·이미지·갤러리를 의도적으로 유지했다. 도표를 새로 만들거나 렌더하지 않았다.

요청한 소스·영문 반영과 핵심 효과·대표 UI·정상 완료 검증을 마쳤다. 새 정신 저장은 위 fixture 잔존 경고를 포함한 한정 결과로 기록한다. 한국어는 Yeo 대표 중점·정신, 영문은 파시즘 대표 중점과 재로드한 Yeo 정신을 확인했으며 모든 중점·국민정신·결정의 UI를 전수 확인하지 않았다. 구저장 자동 소급·정권 복귀 자동 복원은 구현하지 않았고, 구저장 호환·전체 정치 입구의 자연 진행·장기 AI/균형·다른 DLC·멀티플레이는 미검증이다. 이 제한을 전체 모드 무결성이나 무오류로 바꾸지 않는다.

변경 조각의 기존 CRLF 바이트를 유지했다. 기본 `git diff --check`는 `.part`의 CR을 trailing whitespace로 보고했으나, 설정 파일을 바꾸지 않는 `git -c core.whitespace=cr-at-eol diff --check`는 통과했다. 외부 영문 저장소의 diff 검사도 통과했으며 LF→CRLF 안내만 있었다. 마지막 런타임 조립 확인은174출력·12,618조각·0 stale다. 스테이징·커밋·푸시는 하지 않았다.

기존 정리 미결은 `docs/assets/korean-fascist-mobilization-validation-20260923/`의 시험 PNG **4개·815,391바이트**다. 이번 구현은 해당 과거 자료의 정리 승인이 아니며 이동·삭제하지 않았다. 새 helper·진단·로그·백업·시험 출력은 위 외부 경로에 둔다. 원작과 설치본을 수정하거나 Git 이력·외부 게시 상태를 바꾸지 않았다.
