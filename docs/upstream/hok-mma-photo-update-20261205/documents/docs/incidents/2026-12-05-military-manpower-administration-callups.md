# 병무청 국민정신과 다섯 차례 추가 소집 구현

작성: **2026-12-05 (Asia/Seoul)**. 상태: **구현·번역 반영 / 소스25·합성 엔진50 확인 각각0실패 / 실제5회·저장 재로드·상실 중단·AI 종료 제한 확인 / 실행 환경 복원 완료**. 각 검증의 조건과 관측하지 않은 항목은 아래에서 구분한다.

후속으로 사용자가 선택한 한국 청년·입영통지서 AI 사진풍 이미지로 공통 삽화를 교체했다. 기존 행군 그림의 UI 증거와 새 그림의 확인은 [최신 삽화 교체 기록](#korean-youth-callup-art-20261205)에서 구분한다.

사용자가 [통합 계획10절](../HOK_KOREAN_COMMUNIST_FASCIST_REWARD_PROSE_PLAN.md#military-manpower-agency-callup-plan)을 인용하며 구현을 승인했다. 앞선 문서 전용 단계와 공산·파시즘 보상 변경의 70/76 검사는 이번 사건 검증이 아니다. 기존 작업을 보존하고 병무청 후속만 구현한다. 커밋·푸시·패키징·업로드는 승인 범위에 없으며 수행하지 않았다.

## 기준과 적용 범위

| 항목 | 이번 기준 |
|---|---|
| 작업 소스 | `C:/hoi/hearts_of_korea`, `feat/korean-focus-expansion-ai`, HEAD `c67b3f58ce03fd8a2b40b6a279efdb9fa568f71c`와 기존 미커밋 보상·현지화·문서 작업 |
| 실제 설치본 | `C:/Program Files (x86)/Steam/steamapps/common/Hearts of Iron IV`, Operation Postern `v1.20.1.0.0fd1`. 선언된 `1.19.*`는 변경하지 않음 |
| 실제 user-data | `C:/Users/jaewo/OneDrive/문서/Paradox Interactive/Hearts of Iron IV` |
| 원래 모드·언어 | HOK → 별도 English Translation, 이번 시작 시 보관한 settings/pdx_settings는 모두 `l_korean`, `disabled_dlcs=[]`. 앞선 대화의 영문 화면 설명과 이번 설정 백업을 구분한다. 실제 영문 검증은 별도 `l_english` 프로필로 수행했으며 실행별 DLC·체크섬을 따로 기록 |
| 외부 영문 | `C:/hoi/Hearts of Korea English Translation Anime Modder's Edition`, `main`, HEAD `8f12d08001b99758dbb725fbf4476b6a61447909`와 이전 번역 미커밋 변경 보존 |
| 원작 | Workshop `2898629778`과 설치 바닐라는 읽기 전용 근거. 원작자 기여·기존 ID·등록 경로 보존 |
| 이번 자료 루트 | `C:/hoi/test/mma-callup-20261205-01/`. 영문 고유 검토는 `C:/hoi/test/hok-english-translation-anime/mma-callup-20261205-01/` |

기존 「국민동원 체계 I·II」의 표시명을 **병무청 I·II**로 변경하고, 설명을 “귀하는 현역병 입영 대상자입니다.”로 시작하는 통지문과 국가의 의무·영광을 강조하는 문구로 바꿨다. 징병 비율 I +5%p·II 최종 +10%p, 계수20/30%·동원 속도20/30%, 별도 숙련인력의 생산효율 증가15%, 기존 산업 연구와 명부 인력175,000은 유지한다.

「국민 총동원령」의 I→II 교체와 I 미보유 직접 II 지급 뒤 공통 지점에서 계획을 한 번만 시작한다. 첫90일 후 사건, 각 선택 처리90일 후 다음 사건이며 수락100,000·보류0이다. 양쪽 모두 한 회차를 소비하고 5회 이후 사건만 끝난다. 모두 수락하면 추가500,000, 기존175,000과 합하면675,000이며 자연 인력 증가·징병 비율 효과는 별도다. 추가 비용·불이익·사단 생성·징병법 변경은 없다.

## 편집 입력과 호출 관계

| 파일·ID | 책임·분기 |
|---|---|
| [381 완료 보상 입력](../../src/runtime/common/national_focus/korea/381_focus_HOK_KOR_nrsc_manpower_coordination/07_completion_reward.part) | 두 정신 지급 분기 뒤 사용자 안내와 `HOK_KOR_mma_callup_begin`. 생성 출력은 [korea.txt](../../common/national_focus/korea.txt)이며 기존 조립기로 생성 |
| [국가 효과](../../common/scripted_effects/HOK_KOR_mma_callup_effects.txt) | 시작·재확인·종료·5개 dispatch/accept/defer/finish. 국가 scope, 고정 호출이며 매개변수·지리 참조 없음 |
| [조건](../../common/scripted_triggers/HOK_KOR_mma_callup_triggers.txt) | 시작·미종료·파시즘·II, 회차 일치와 shown/popup/resolved/awaiting 상태를 검증 |
| [사건](../../events/HOK_KOR_mma_callup.txt) | `HOK_KOR_MMA.11`–`.15`는 숨은 예약 전달, `.1`–`.5`는 표시 사건. 각 ID 1회와 국가별 중복 guard를 함께 사용 |
| [정부 변경 후크](../../common/on_actions/HOK_KOR_mma_callup_on_actions.txt) | 변경된 국가의 시작·미종료 상태만 검사. 전 세계 일일 검사 없음 |
| [II 정신](../../common/ideas/HOK_KOR_fascist_mobilization__002_HOK_KOR_nrsc_manpower_administration_2.txt) | `on_remove`에서 같은 종료 계열 호출. 기존 취소·보정 유지 |
| 공유 표시 입력 | `src/runtime/presentation/localisation/shared/HOK_KOR_fascist_mobilization/`의 focus/national_spirit 조각. 양 locale header에 같은 기여 주석 |
| 새 사건 표시 | [Korean](../../localisation/korean/HOK_KOR_mma_callup_l_korean.yml)·[English](../../localisation/english/HOK_KOR_mma_callup_l_english.yml) 24키. 직접 유지 파일이며 본체 두 채널은 같은 한국어 본문 |
| 사건 그림 | [전용 GFX](../../interface/HOK_KOR_mma_callup_event_pictures.gfx)의 `GFX_HOK_KOR_mma_callup_event_march` → `gfx/event_pictures/HOK_KOR/mma_callup/report_event_korean_war_march.dds`. 설치 바닐라의 보병 행군 그림을 프로젝트에 동일 바이트 복사. 최초 fighters 재사용은 UI에서 비행장 장면임을 확인해 교체했으며 원래 civic 그림·등록은 보존 |

표시 이름·그림 경로는 저장 ID와 구분한다. 신규 event·helper는 `HOK_KOR_` 규약을 따르고 기존 focus·idea·sprite·완료 이력은 유지한다. 본체 두 채널6개 기존 표시값과 새24키, 실제 외부 en-GB의 대응값을 함께 변경했다. 기존 영문 다른8파일은 이번 기준 사본과 동일하다.

## 영속 상태와 경계

국가 표식 `HOK_KOR_mma_callup_` 아래 started/ended/completed/stopped_government/stopped_idea, awaiting_choice, 회차별 scheduled/shown/popup/resolved를 둔다. 같은 접두어의 round/resolved_count/accepted_count 변수는 현재·처리·수락 회차다. 내부 값은 hidden 효과·조건으로 처리하고 플레이어에게 원시 이름을 노출하지 않는다.

수락·보류는 자격·현재 회차·미처리·열린 통지·응답 대기·처리횟수<5를 다시 검사한다. 수락은 처리 표식을 먼저 세운 뒤 인력100,000을 지급한다. 마무리가 응답 대기를 해제하고 다음 회차를 한 번 예약하므로 같은 응답을 반복해도 지급하지 않는다. 5회 끝나면 ended/completed만 세우고 II를 유지한다.

정부 또는 II 상실은 즉시 영구 종료하고 예약/팝업 유효 표식을 지운다. 엔진 큐 자체를 삭제하는 미확인 명령은 사용하지 않으며, 나중에 도착한 예약은 trigger로 무효화한다. 열린 통지는 선택 시 재검사하며 추가 지급·예약 없이 닫는다. 실제로 이미 열린 창의 A/B 목록은 상실 뒤에도 유지되므로 툴팁에 유효 조건과 무효 통지 처리를 명시했다. 별도 무효 선택지는 최초 표시의 대체 경로이며 열린 창에 자동 추가된다고 보장하지 않는다. 이 문구는 이미 처리된 오래된 통지에도 맞도록 계획 전체가 끝났다고 단정하지 않는다.

구정부 복귀·II 재취득·재호출로 시작 상태를 초기화하지 않는다. 적용 전 완료 이력이나 II 단순 보유만 보고 소급 시작하는 startup/load 보정도 없다. AI는 동일한 제한 아래 수락100·보류0·무효닫기1 가중치다. 무료100,000과 무효과의 선택이므로 사람의 보류는 역할놀이 선택이다.

설치 바닐라의 `common/ideas/afghanistan.txt:916`, `australia.txt:34`와 기존 HOK의 국가 idea `on_remove`, `common/on_actions/00_on_actions.txt:1309`와 `07_nsb_on_actions.txt:1257`의 `on_government_change`를 근거로 같은 국가 문맥을 사용했다. 기본 `EVENT_TIMEOUT_DEFAULT=13`으로 자동 선택되지 않도록 표시 사건에 양의 `timeout_days=365000`을 명시했다. 무한 sentinel을 검증 없이 사용하지 않은 **1000년 대기값**이며 무제한 엔진 지원의 주장은 아니다.

## 변경 영향 대장

| 대상 | 처리 | 검증과 한계 |
|---|---|---|
| I/II 이름·설명과 숙련인력의 옛 기관명 | 수정 | 본체 공유 입력과 외부 번역 대응. 실제 화면은 후속 기록 |
| 381 두 지급 분기·효과 안내 | 수정 | 공통 시작; 선행·기간·좌표·AI·기존 보상 유지. 다른474개 중점 token 보존 |
| 새5회와 두 선택·무효닫기 | 추가 | 24키·5개 보상·5개90일 예약·AI 수치·참조 정적 확인. helper 강제 실행과 UI는 구분 |
| II 제거와 정부 변경 | 수정 | 일일 감시 없이 callback. 같은 효과 안의 상실→복귀는 native 강제 검사 통과 |
| 기존 인력·비율·계수·속도·연구·숙련효과 | 의도적 유지 | II는 on_remove 추가 외 token 동일. 다른 노선 보상 변경 없음 |
| 아이콘2개·사건 삽화1개 | 적용 | [아이콘 출처](../HOK_KOREAN_FASCIST_MOBILIZATION_ICON_CREDITS.md)와 manifest. 정부 공통 태극/OFL 글꼴·기존 프레임의 입력 권리를 구분하고 별도 보병 그림은 바닐라 동일 사본. 실제 화면은 아래 실행 기록 |
| 공산주의·다른 파시즘 모듈·지도·인구·징병법·신규 사단 | 제외 | 이번 요청과 무관. 이전 미커밋 작업 보존 |
| 기존 시험 PNG4개·815,391바이트 | 정리 미결 유지 | `docs/assets/korean-fascist-mobilization-validation-20260923/`, 이동·삭제 권한 없음 |

## 검증 기록과 자료

| 층 | 현재 결과 |
|---|---|
| 소스 | `source-validation.json` 25확인/0실패. 기존475개 중점 ID·순서, 381 reward 외 token, II on_remove 외 token, 24키 BOM/CRLF/paired 본문/영문 대응·helper/event 참조·국내 그림·5개100,000/90일 예약·AI·timeout 확인 |
| 합성 강제 엔진 | PID11292, 1936.1.1.12의 `forced-01`에서 50확인/0실패·예상50개 누락/추가0. 실제381 보상으로 시작·I 교체, helper 직접 호출+합성 popup 상태로 5수락 정확500,000·5보류0·중복·5회 종료·II 유지·같은 효과의 정부/II 상실 후 즉시 복귀 차단 확인. **실제 열린 창·자연90일의 증거 아님** |
| 한국어 정상 중점·첫 두 회차 | PID568, 선행만 합성 완료한 뒤 최종381을 UI로 직접 시작·완료. UI 표시35일이며 시작 때의 미사용 진행분도 포함하므로 정확35일 경과 실측과 구분한다. 생산 started `1936.2.4.1`→첫 shown `5.5.1`→수락 `7.13.8`→둘째 shown `10.11.8`→보류·3회 예약 `11.1.1`. 첫 사건은 두 달 넘게 미응답 상태로 유지했고 다음 사건은 겹치지 않았다. 수락 전후 같은 일시정지 시점 UI691.14K→791.14K, 보류 전후1.07M 유지. 최초 I/II 이름·마크·수치·설명·중점90일/5회 안내·1/5와2/5 본문·양 선택을 실제 확인 |
| 한국어 표시 후속 | II 설명의 꺾쇠 인용 부호가 `?`로 렌더되는 것을 발견해 `국민 총동원령 중점 완료 후`로 수정·양 채널 재조립. 최초 오류 화면은 `korean-spirit-II-initial-bracket-glyph.png`로 보존. 이후 PID15632/19696 전체 재시작에서 새 보병 그림과 수정 설명을 확인했다. 아래 후속 증거를 따르며 이전 fighters 화면을 최종 삽화 증거로 쓰지 않음 |
| 중간 저장 판독 | 새 `KOR_1936_11_01_01_temp.hoi4` 71,545,713바이트, 외부 `saves/normal-after-two.hoi4`와 SHA-256 `ee0bdf7edf738d4500d75da307fc359ac41747ef00f13ee29a1638c5b0012242` 동일. 저장 round3/resolved2/accepted1·II있음/I없음·scheduled3·미응답없음·delayed `.13`의 months3/hours0/days0·KOR scope 확인. 변수명은 저장에서 소문자로 정규화됨. 11개 저장 판독 통과이며 실제 재로드 증거와 구분 |
| 실제 영문 재시작·남은 회차 | PID15632, 실제 HOK→외부 번역2개·checksum3003·DLC38의 no-debug 전체 재시작에서 위 저장을 불러옴. 1936.11.1.1의 II·인력·영문 이름/설명·기존수치를 실제 확인. 이후 다섯 회차·무재발·최종 저장은 아래 후속 절에서 완료했으며 AI는 별도 실행으로 기록 |

외부 `baseline/source-inventory.json`은 시작 당시15,955파일의 해시·크기, `source-before/`는 관련 텍스트 기준 사본이다. `baseline/user-config/`와 `config-index.json`은 설정/pointer8개 원본, `existing-saves.json`은 기존211개 저장의 크기·수정시각이다. `logs-before/`는 첫 실행 전 로그 사본이다. 실제 게임 원본은 user-data에 두며 외부 사본만 증거로 사용한다.

`build_harness.py`·`overlays/`·`runtime_control.py`·`check_source.py`는 이번 외부 검증 도구이며 배포 입력이 아니다. `expected-forced.json`과 `runtime-results/forced-01/assertion-readback.json`은 예상·실제50개 대조다. helper 진단은 합성 응답 상태를 만들기 때문에 실제 사건 옵션 연결은 별도 정상 진행으로 확인한다. 실행 중 게임이 종료되기 전에 다음 설정 준비가 차단되어 이전 profile로 시작된 PID16680은 검증 결과에서 제외했고, 식별 후 해당 소유 프로세스만 종료했다. 원래 Steam·Notepad/Notepad++는 보존 대상이다.

정적·실제 UI·실행 효과·저장 및 설정 복원 결과는 합산하지 않는다. 기존 루마니아 훈장 정의 누락·함장 현지화 충돌·지도 건물·비활성 descriptor·저장 이름 변경 경고는 이전 사건 기록과 대조하며 이번 기능의 새 결함과 구분한다. 다른 DLC·멀티플레이·모든 기존 캠페인 호환성은 이번 결과만으로 보장하지 않는다.

## 실제 영문 재로드와 다섯 회차 완료

PID15632는 진단 overlay 없이 실제 HOK → 외부 영문 두 모드만으로 완전히 재시작한 no-debug 실행이다. 체크섬3003·DLC38이며, 두 회차를 처리한 신규 저장을 UI로 불러온 뒤 남아 있던 세 번째 예약이 자연 진행으로 이어졌다. 병무청 II의 실제 영문 이름·설명·마크·기존 수치와 3/4/5회차 본문·선택지를 확인했다. 새 보병 행군 삽화도 이 재시작에서 정상 표시됐다. 처음 두 회차의 비행장 그림은 최종 삽화 검증으로 사용하지 않는다.

| 실제 선택 | 같은 일시정지 시점의 인력 표시 | 결과 |
|---|---|---|
| 3회 수락 | 1.32M → 1.42M | 즉시100,000, 다음 예약 |
| 4회 수락, 1937.9.6.22 | 1.96M → 2.06M | 즉시100,000, 다음 예약 |
| 5회 보류, 1937.12.25.5 | 2.35M → 2.35M | 추가 지급 없이 마지막 회차 소비 |

합쳐서 A/B/A/A/B로 다섯 차례를 처리했다. 이후 1938.4.15.1까지 90일을 넘겨 진행했고 여섯 번째 소집은 발생하지 않았으며 II 아이콘은 유지됐다. 게임 UI에서 고유 이름 `KOR_1938_04_15_01`과 `_temp` 파일 모두 존재하지 않음을 확인한 뒤 신규 저장을 만들었다. 실제 생성 파일은 기존 환경의 이름 변경 경고 때문에 `KOR_1938_04_15_01_temp.hoi4`이며 수동으로 이름을 바꾸거나 기존 저장을 덮어쓰지 않았다. 최종 저장 판독·자격 상실 예외·AI·설정 복원 결과는 후속 검사와 구분한다.

증거는 외부 `ui-evidence/english-clean-reload-spirit-II.png`, `english-round3-before.png`·`english-round3-accepted-after.png`, `english-round4-before.png`·`english-round4-accepted-after.png`, `english-round5-defer-before.png`·`english-round5-deferred-after.png`, `english-after-fifth-no-sixth.png`와 `runtime-results/normal-english-completed/`다. 1937년 이후 자연 인구·동원 증가가 포함된 전체 인력 수치를 사건만의 순수 누적 보상으로 계산하지 않는다.

최종 저장 사본 `saves/normal-completed.hoi4`는 72,075,887바이트, SHA-256 `19df0615da861a7ef6468e5ca602621ad0045ede48524dd70558348c1e73c19e`이며 원본 크기·수정시각과 사본 해시를 대조했다. `normal-completed-readback.json`의 **19개 확인이 모두 통과**했다. 회차5/처리5/수락3, shown/resolved1..5 보유, ended/completed는 둘 다 `1937.12.25.5`, II 유지/I 없음, 남은 MMA 예약·응답대기·popup0을 확인했다. 전역 발동 이력은 보이는 `.1`~`.5`와 숨은 `.11`~`.15`의 정확히10개이며 진단 사건·6회차는 없다. 앞선 두 회차 저장의 원본·사본 해시·원본 수정시각과 시작/1·2회차 flag 날짜도 그대로 이어진다. 개별 A/B 선택을 따로 기록하는 flag는 없으므로 저장 자체는 수락 합계3을 증명하며 각 회차 선택은 UI 증거와 함께 판단한다.

새 한국어 PID19696 전체 재시작에서는 수정된 `국민 총동원령 중점 완료 후` 문구가 물음표 없이 표시되는 것과 II 마크·10%/30%/30% 수치를 확인했다. `ui-evidence/korean-spirit-II-corrected-restart.png`가 최종 한국어 설명 증거이며 최초 괄호 오류 화면과 구분한다.

## 미응답 저장과 자격 상실 — 최초 실행과 표시 수리

외부 `loss-open` overlay는 초기 I/II가 없는 새 KOR에서 실제381 보상을 직접 완료하는 경로만 준비했다. 생산 사건·90일 예약은 덮어쓰거나 앞당기지 않았다. PID19696의 첫 실제 popup은 `1936.4.1.24`의 일일 tick91에서 확인됐고, 다음 예약은 없었다. `1936.4.13.24`에 두 파일명 모두 없음을 확인한 뒤 신규 `KOR_1936_04_13_24_temp.hoi4`를 만들고 같은 프로세스 UI로 불러왔다. 첫 통지서·두 선택·인력310.74K가 그대로 이어졌다. `ui-evidence/korean-loss-open-reloaded-unanswered.png`는 이 실제 재로드 증거다.

외부 `saves/loss-open-unanswered.hoi4`와 판독 JSON의 **19개 확인이 모두 통과**했다. 원본·사본 SHA-256은 `7a1c522bb6eb380007812534ac0a17e9e77e57007e1b2752fefaea9a63d03df4`, 원본 크기·수정시각 보존을 확인했다. 회차1/처리0/수락0, shown/popup1·awaiting, 미래 MMA 예약0, 전역 `pending_events`의 KOR 수신 `.1`/pending_id29와 timeout `2936.4.1.12`가 있다. 이때 fixture open_days12이고 정부 상실은 아직 발생하지 않았다.

재로드 후 첫 통지를 16일 미응답으로 유지한 `1936.4.17.24`에 fixture가 정부를 상실·즉시 복귀시키고 II를 다시 지급했다. 즉시 영구 종료·대기/예약 해제·재시작 차단을 확인했다. 이미 열린 창의 A/B 문구는 그대로 남았으며 별도 무효 버튼으로 자동 전환되지 않았다. `1936.5.6.17`에 기존 수락 버튼을 실제 눌러도 인력371.31K가 그대로이고 창만 닫혔다. 최초 blank-options 화면은 순간적인 렌더 프레임이었으며 softlock 근거로 사용하지 않는다. 사진 `korean-loss-open-cached-options-before.png`와 `korean-loss-open-cached-accept-no-award.png`를 구분한다.

따라서 엔진의 동적 버튼 전환을 전제하지 않고 **기존 accept/defer/next/complete 툴팁4개**에 유효한 계획에서만 보상이 실행되며, 이미 처리했거나 종료된 통지는 어느 선택도 무지급·무예약으로 닫힌다고 명시했다. 한글 본문 두 채널과 실제 외부 영문을 함께 수정했다. 새 키·게임플레이·타이머·저장 구조 변화는 없다. `cancelled`의 최초 조건부 대체 경로는 보존하지만 이미 열린 A/B를 자동 교체하는 검증 결과로 세지 않는다. D20의 호출 관계는 같아 다크 Mermaid 원본·렌더는 유지하고 표·수명주기 설명을 실제 동작에 맞췄다. 수정 뒤 소스25확인·0실패이며, 수정 툴팁의 전체 재시작 UI는 후속 실행으로 확인한다.

최초 실행은 상실 후90일인 `1936.7.16.24`까지 다음 소집·재시작·인력 지급·처리 횟수 증가가 없었다. `runtime-results/loss-open-01/`의 예상7개 PASS와 최종 END는 강제50과 구분한다. 미응답 재로드·실제 선택·자연90일 관측이며, 일반 정치 진행에서 정부를 잃은 재현이 아니라 외부 fixture의 정부 변경 주입이라는 한계를 유지한다.

## 수정 안내의 전체 재시작과 종료 저장

PID22748은 같은 두 모드·한국어·체크섬9302의 새 debug 프로세스에서 미응답 저장을 불러왔다. `ui-evidence/korean-tooltip-r2-accept.png`·`korean-tooltip-r2-defer.png`에서 수정한 수락·보류·다음 회차 안내가 모두 화면 안에 읽히고 조건·숫자가 맞는 것을 확인했다. debug event ID 표시는 디버그 세션의 표시이며 일반 현지화 누락으로 분류하지 않는다. 5회 전용 `complete_tt`의 새 문구는 정적 대응을 확인했으며 이 세션의 1회 화면으로 5회 툴팁 UI까지 검증했다고 하지 않는다.

같은 `1936.4.17.24`에 정부 상실·복귀 차단3개가 다시 통과했다. `1936.5.5.1`에는 무효 상태에서 기존 보류 버튼 툴팁에도 새 조건이 표시됐고, 실제 선택 뒤 인력368.70K가 그대로이며 통지서가 닫혔다. `korean-tooltip-r2-invalid-before.png`·`korean-tooltip-r2-invalid-closed.png`가 이 관측이다. 숫자·타이머·helper는 수정하지 않았으므로 기존 강제50·자연5회·상실7 검사는 해당 로직의 증거로 유지하고 새 문구 확인과 합산하지 않는다.

두 파일명 모두 없음을 확인한 뒤 새 `KOR_1936_05_05_01_temp.hoi4`를 만들었다. 외부 사본 `saves/loss-ended.hoi4`는 71,392,348바이트, SHA-256 `8d5c4e6e45578aa65f33e10b1e000076a0475ca1627054a56d33c95f96cee232`다. `loss-ended-readback.json` **18개 확인 모두 통과**: ended/stopped_government `1936.4.17.24`, 완료 표식 없음, 회차1/처리0/수락0, II 있음/I 없음, shown1/미resolved1, pending·미래 예약·popup·awaiting·scheduled0이다. 첫 미응답 저장의 started/shown1 이력과 `.1/.11` 발동 이력도 동일하다. 원본 해시·크기·수정시각을 보존했다. 이 저장도 같은 프로세스 UI로 재로드해 1936.5.5.1의 인력·닫힌 통지 상태가 이어지는 것을 확인했으며 후속90일 관측은 별도 기록한다.

## 예약 상태에서 상실한 뒤 원래 기한 경과

별도 새 게임 PID19928은 한국어 HOK+외부 `loss-pending` 두 모드의 debug 실행이다. I/II가 없는 상태에서 실제381 보상을 직접 완료해 원래90일 예약을 만들었다. `1936.1.10.24`에 아직 원래 예약만 대기하는 것을 확인한 뒤 fixture가 같은 effect에서 정권 상실·즉시 복귀와 II 재지급을 주입했다. 생산 정부 변경 후크가 즉시 영구 종료했고 새 시작은 없었다. 원래 예약을 당기거나 새 사건을 추가하지 않고 `1936.4.1.24`까지 자연 진행하자, 원래 기한이 지나도 popup·추가 지급·처리 증가·재시작이 없었다. 실행 속도는 CLI 인자만으로 단정하지 않고 화면의 + 버튼으로 최종5단계까지 올렸다.

`runtime-results/loss-pending-01/`의 기대6개 PASS와 END는 열린 창의 `loss-open`7개 및 강제50개와 별도다. 독립 `agent-log-review/loss-pending-review.md`·JSON은 **6 PASS/0 FAIL, 순서 일치, 누락·추가·중복0, END1회**를 확인했다. 체크섬f955·DLC38이며 error18행은 벽시각을 제외하면 forced와 같은 기존 경고다. 신규 MMA 오류는 없다. `ui-evidence/korean-loss-pending-after-original-due.png`는 `1936.4.7.11`의 통지 없는 화면이다. AI·최종 복원 결과는 후속으로 기록한다.

## 로그 귀속과 알려진 한계

고정 로그의 독립 검토는 외부 `agent-log-review/review.md`와 `progress-and-loss-open-review.md`·JSON에 있다. **신규 MMA 파싱·현지화·그림 오류는 0건**이지만 전체 게임 오류0을 뜻하지 않는다. 한국어 정상 진행 `error.log`32행은 기존18·스페인12·save/continue 이름 변경2로 구분했다. 같은 스페인 패턴은 기존 2026-09-23 기록에도 있고 설치본 `LAR_Spain.txt` 주소이며 HOK/번역 동명 override가 없지만 vanilla-only 재현 없이 근본 귀속을 확정하지 않는다. 실제 영문 진행21행은 descriptor7·루마니아10·스페인2·저장 이름 변경2다. 한국어 loss-open21행은 기존18·저장2·random 이름 변경1이다.

한국어 정상 `game.log`는 shown2까지만이므로 두 번째 응답 완료는 저장 판독으로 확인한다. 실제 영문은 seed 미활성이라 MMA 진단로그0이 정상이며 다섯 회차 완료는 UI·저장으로 증명했다. 영문 no-debug의 text/system_debug 로그0을 기존 함장 충돌의 수리 증거로 쓰지 않는다. 이 검토는 고정된 이전 실행이며 이후 문구 수정이나 다른 실행의 로그까지 자동 통과시키지 않는다.

## 영구 중단·완료 저장 재로드 후 판독

PID22748에서 종료 저장을 불러온 뒤에도 fixture의 상실90일 조건이 `1936.7.16.24`에 통과했고 재시작·다음 표시·추가 인력·처리 증가가 없었다. `runtime-results/loss-open-tooltip-r2/`는 저장 뒤 남은 **후속4개 PASS·0 FAIL·END1**이 순서까지 맞다. 처음3개는 저장에 포함된 앞선 단계라 새 로그에 다시 찍히지 않았으며 누락 실패나 새 통과로 세지 않는다. 상실90일의 실제 재로드 관측은 `korean-loss-ended-reloaded-no-restart.png`와 함께 판단한다.

이어 같은 한국어 HOK+loss overlay 두 모드 세션에서 원래 영문 정상 완료 저장 `KOR_1938_04_15_01_temp.hoi4`를 UI로 불러왔다. 1938.4.15.1의 인력2.65M·닫힌 통지가 이어졌고 1938.5.7.22까지 소집 재개가 없었다. 두 파일명 모두 없음을 확인한 뒤 새 `KOR_1938_05_07_22_temp.hoi4`를 작성했다. `korean-completed-save-reloaded.png`와 `runtime-results/completed-reloaded/`는 이 구성을 증명하며 실제 영문 활성 구성의 재로드라고 표시하지 않는다.

외부 `saves/normal-completed-reloaded.hoi4`는 74,581,178바이트, SHA-256 `c4bda44e2c6bc772fa82dca10f271b1e155c59847c5b57f47654bc1160a8ab83`다. 판독 **17개 확인 모두 통과**: 이전 완료 저장의 생산 MMA flag13개와 전체 value/date·변수·발동 이력10개가 정확히 동일하고, 회차5/처리5/수락3·ended/completed·II 유지/I 없음·futurequeue/pending/awaiting/popup/scheduled0이다. LOSS 진단 flag·변수0으로 이 저장에서는 해당 overlay가 시작하지 않은 것도 확인했다. 이전 완료 원본·사본 해시와 원본 수정시각도 그대로다. 새 사본과 원본 크기·해시·수정시각 보존은 `normal-completed-reloaded-readback.json`에 있다.

## 실제 AI의 다섯 수락과 종료 후 대기

PID14248은 HOK·실제 영문 번역·외부 AI fixture 세 모드의 새 debug 프로세스이며, 플레이어는 SWI이고 `-noai`는 사용하지 않았다. 체크섬dcb5·DLC38·`l_english`다. 화면에서 속도5로 올린 뒤 자연 진행했다. fixture는 선행과381 완료 상태만 준비하고 생산90일 예약·사건·AI 선택을 대신 실행하지 않는다. `ai_country_is_ai`로 KOR의 AI 여부를 확인했다.

| 일일 observer가 처리를 확인한 게임 시점 | 처리/수락 누계 |
|---|---|
| 1936.4.1.24 | 1/1 |
| 1936.6.30.24 | 2/2 |
| 1936.9.28.24 | 3/3 |
| 1936.12.27.24 | 4/4 |
| 1937.3.27.24 | 5/5·completed/ended·II 유지 |

각 시각은 일일 관측 시점이며 선택이 일어난 정확한 시간의 별도 계측으로 표현하지 않는다. 다섯째 완료는 daily tick451에서 관측됐고, `1937.6.26.24`의 tick542까지 완료 후 일일 tick91회를 더 진행하여 **`ai_after_fifth_90_days_cap_no_sixth`가 통과**했다. 종료/완료 표식·5/5/5·파시즘·II 유지/I 없음·표시/처리 이력1..5·응답대기/예약/popup0을 확인했다. `runtime-results/ai-01/`을 고정 복사한 뒤 다른 저장의 영문 UI 검토를 시작했으므로 이후 로그를 이 AI 증거에 혼합하지 않는다.

AI 검증은 이 한 번의 자연 진행 실행 안의 **기대3개 확인 항목**이다. AI3회 실행이나 첫 정치 선택부터의 자연 중점 진행을 뜻하지 않는다. `ui-evidence/ai-swiss-player-start.png`와 `ai-after-fifth-90-days.png`는 다른 나라 플레이어의 실제 화면이다. 독립 `agent-log-review/ai-review.md`·JSON에서 **3 PASS/0 FAIL, 기대순서 일치, 누락·추가·중복0, BEGIN/END 각1**과 신규 MMA 경고0을 확인했다.

고정 AI 로그에는 종료 검사 후 며칠의 진행도 포함돼 있다. 전역 error23행은 기존18행과 스페인 인물 승진2행·일본 월간 요구 zero-chance3행으로 구분했다. 전자는 설치 `LAR_Spain.txt:6959,7344`의 과거 재발 기록을 확인했고, 후자는 HOK `14_sea_on_actions.txt:2306`에서 나왔으나 해당 파일은 작업 전 baseline과 해시가 같다. 두 증상의 이번 원인은 **UNPROVEN**이며 새 MMA 경고0을 전체 로그 무오류로 확대하지 않는다. 세부 출처·원문과 기존 함장13키/26레코드의 대조도 같은 독립 기록에 있다.

## 최신 영문 툴팁의 실제 표시

AI 로그를 보관한 뒤 같은 PID14248의 실제 영문 HOK+번역+AI fixture 세 모드에서 `KOR_1936_04_13_24_temp.hoi4`를 UI로 불러왔다. `1936.4.13.24`에 일시정지된 채 인력310.74K와 첫 미응답 통지가 이어졌다. 선택을 누르거나 새 저장을 만들지 않고 `accept/defer/next` 최신 툴팁3종을 확인했다. 100,000·회차 소모·무비용·90일·정부/II 상실의 영구 종료·종료 통지의 무지급 닫기가 모두 화면 안에 표시됐다. 증거는 `ui-evidence/english-final-tooltip-accept.png`·`english-final-tooltip-defer.png`와 별도 `runtime-results/english-final-tooltips/`다. 최신5회 전용 `complete_tt`는 양 언어 모두 정적 확인이며 이번1회차 화면을 그 UI 증거로 세지 않는다.

## 실행 환경 복원과 남긴 자료

모든 작업 소유 HOI4가 종료된 뒤 `runtime_control.py restore`를 실행했다. 외부 `restoration.json`은 **설정/pointer8개 byte 동일, 기존 저장211개의 크기·수정시각 변경0**을 확인한다. 원래 HOK→외부 영문 모드 목록과 `l_korean` 설정으로 돌아갔고, 각 절에 기록한 고유 신규 저장5개와 외부 증거 사본만 추가로 남겼다. 기존 저장 덮어쓰기·이름 변경·삭제는 하지 않았다.

Steam이 종료 상태로 돌아오도록 부모 PID와 생성 시각을 확인한 작업 소유 debug Notepad stub18개만 정리했다. `owned-debug-helper-cleanup.json`에 대상이 있다. 원래 Notepad7124·Notepad++17508·Steam24216은 유지했고, HOI4 프로세스가 없는 상태에서 `ui-evidence/restored-steam-play.png`의 녹색 플레이 버튼을 직접 확인했다. 저장소의 기존 시험 PNG4개는 위 표의 정리 미결로 유지한다.

<a id="korean-youth-callup-art-20261205"></a>

## 한국 청년·입영통지서 삽화 교체

사용자가 앞선 행군 사진의 인물이 의도한 한국 청년과 맞지 않는다고 지적하고, 새로 생성된 통지서 사진풍 이미지를 선택해 **“이걸로 적용해줘”**라고 승인했다. 이번은 그림 적용 범위다. 같은 branch/HEAD의 기존 미커밋 사건·보상 작업을 보존했고 효과·회차·주기·선택지·국민정신은 변경하지 않았다.

새 외부 작업 루트는 `C:/hoi/test/mma-callup-art-20261205-01/`다. `baseline/snapshot.json`과 `source-before/`에는 교체 직전 관련12파일·Git 상태를, `user-config/`에는 설정/pointer8개를, `logs-before/`에는 이전 실행 로그를 보관했다. 이번 시작 시 기존 저장은216개이며 앞선211개와 그 작업에서 추가한5개를 포함한다. 이전211개 검증을 이번216개 검증으로 바꿔 적지 않는다.

| 후보·대상 | 처리 | 근거·범위 |
|---|---|---|
| 공통 `report_event_korean_war_march.dds` | 수정 | 선택한 한국 청년3명·입영통지서 AI 이미지로 중앙 사진만 교체. 기존 파일명·210×176 BGRA32·1frame/no mips·헤더/알파/테두리 보존 |
| `src/artwork/HOK_KOR/mma_callup/`의 PNG·prompt.txt | 추가 | 승인된 제작 원본과 실제 생성 프롬프트. 시험/진단 파일이 아닌 유지 소스이며 런타임은 로컬 DDS만 참조 |
| 보이는 `.1`~`.5`와 전용 GFX | 의도적 유지 | 5사건 모두 같은 기존 sprite→동일 texture 상대경로. GFX에는 후속 교체 기여 주석만 추가 |
| 숨은 `.11`~`.15` | 제외 | 원래 picture가 없으며 이번에도 붙이지 않음 |
| 사건·helper·후크·II 효과와 두 정신 아이콘 | 의도적 유지 | 이번 기준 사본과 바이트 대조. 추가 인력/일정/AI/종료·기존 마크를 변경할 이유가 없음 |
| 활성 영문 번역·다른 서브모드 | 의도적 유지·제외 | 실제 English에는 대상 DDS/GFX/동일sprite override·replace_path가 없음. 비활성 anime 모드는 이번 표시 구성에 포함하지 않음 |
| D13·D20과 로드 도표 | 의도적 유지 | 기존 event→project sprite→동일 local texture 관계가 같아 재렌더하지 않음 |

생성 도구는 `image_gen.imagegen`이고 모델 ID는 노출되지 않았다. 참조 이미지를 전달하지 않은 가상 장면이며 실제 기록사진으로 표시하지 않는다. 생성 원본1374×1145 PNG의 SHA-256은 `3265f8dff3017c3ac4020160ecb65f294044723e3186fa420e701258ab378e43`, 최종 DDS는147,968바이트·SHA-256 `294a9e62ac518971c6d016bc8cead8171273d3b36ba3540a24e7d3c16100efe3`다. 원본/프롬프트·AI 중앙 사진과 유지한 Paradox 프레임의 기여 구분은 [현재 크레딧](../HOK_KOREAN_FASCIST_MOBILIZATION_ICON_CREDITS.md)과 [새 매니페스트 revision](../data/HOK_KOREAN_FASCIST_MOBILIZATION_ICON_MANIFEST.json)을 따른다.

`validation.json`은 기존 DDS128바이트 헤더·전체36,960픽셀 알파·보호 프레임9,772픽셀 RGBA가 동일하고, 불투명 중앙27,188픽셀 RGB만 교체됐음을 확인한다. 원본 전체의 기계적 크기·포맷 변환이며 추가 그림 생성·글자 재작성은 하지 않았다. `preview/generated-callup-210x176.png`를 root와 자산 담당자가 실제 크기로 열어 세 얼굴과 중앙 **입영통지서**를 확인했다.

**실제 UI:** 교체 후 새 프로세스 PID4708, `-debug -noai`, Operation Postern `v1.20.1.0.0fd1`·checksum3003·DLC38·기본 HOK+실제 영문 번역2모드·`l_korean`에서 메뉴를 거쳐 기존 작업 소유 `KOR_1936_04_13_24_temp.hoi4`를 UI로 불러왔다. `1936.4.13.24`·인력310.74K의 일시정지 상태에서 첫 통지의 새 한국 청년3명과 통지서 제목·테두리·두 선택지 표시를 직접 확인했다. 증거는 `ui-evidence/korean-callup-new-art.png`다. 선택·시간 진행·새 저장은 하지 않았다. 실제 UI 표본은1회차이며 나머지4개는 동일 그림 사용처를 소스로 확인한 것이다. 앞선5회 진행·AI·저장 검증은 사건 로직의 교체 전 증거로 유지하고 이번 사진의 새 기능 검사로 합산하지 않는다.

**복원:** 게임 종료 후 `restoration.json`에서 설정8개 byte 동일·기존 저장216개 size/mtime 변경0·새 저장0을 확인했다. 부모4708의 작업 소유 Notepad helper2개만 종료했고 원래 Notepad7124·Notepad++17508·Steam24216을 보존했다. `ui-evidence/restored-steam-play.png`의 녹색 플레이 버튼과 HOI4 프로세스 부재를 확인했다. 기존 시험 PNG4개는 정리 미결로 유지하며 이동·삭제하지 않았다.

새 사진에 대한 런타임 로그는 이번 외부 `runtime-results/`에 별도로 보관했다. 독립 `log-review.md`·JSON에서 **신규 MMA·sprite·texture·DDS·GFX 진단0**을 확인했다. 전역 error19행은 descriptor7·Romanian10·현지화 요약1·map1이다. 교체 전 로그 대비 추가1행은 비활성 anime descriptor의 기존 thumbnail 경고이며 새 그림 파일의 오류가 아니다. 이전 스페인/일본 월간/이름 변경 메시지가 이번 정지 로드에서 없다는 사실을 그 문제의 수리로 해석하지 않는다. 기존 함장13키/26레코드와 river 메시지도 구분했다.

`integration-verification.json`에서 기준12파일 중 이번 대상 DDS·GFX 주석·기록3파일의 변경과, 사건·helper·후크·II 정의·정신아이콘 등 나머지7파일의 바이트 보존을 확인했다. GFX의 주석 외 내용과 기존5개 사건 참조는 동일하며, 제작 원본·프롬프트·실제 DDS·GFX 해시는 새 매니페스트와 일치한다. 생성 출력 조각 변경이 없어 런타임 재조립은 필요하지 않았다. 좁은 삽화 검증이므로 사건 효과 재시험·다른 DLC·영문 UI 추가 실행·멀티플레이 검사는 하지 않았다. 커밋·푸시·배포는 하지 않았다.

## 기존 작업 보존과 조립 확인

아래 보존·조립 결과는 새 사진 교체 전 최초 사건 구현 마감 기준이다. 이번 사진의 제작 원본 추가·공통 DDS 교체와 관련 대조는 위 후속 절과 새 외부 작업 루트를 따른다.

외부 `agent-fascist/final-source-inventory-diff.json`은 2026-12-05 20:40 KST에 기준15,955파일과 당시15,964파일을 대조했다. 미변경15,937·수정18·신규9·삭제0이며 요청 범위 밖 변경은0이다. 이후에는 이 목록 안의 사건 툴팁과 유지 문서만 후속 수정했으므로 당시 개별 해시를 최신 문구의 해시로 재사용하지 않는다. paired locale header 두 개의 기여 주석 외 내용과 이전 크레딧 본문은 보존했고, 기존 시험 PNG4개의 해시도 동일했다. 최종 소스25확인은 새 툴팁 반영 뒤 결과다.

`tools/build_runtime.py --check`는 **174 outputs, 12618 fragments, 0 stale**로 통과했다. 생성물 직접 편집 없이 원본 조각에서 조립했으며, 새 사건 파일은 별도 직접 입력이다. `git -c core.whitespace=cr-at-eol diff --check`도 오류 없이 통과했다. 기존 문서3개에 대한 LF→CRLF 안내는 남아 있으며 이를 없애려고 Git 설정이나 무관한 파일을 바꾸지 않았다. Git 변경 이력·커밋·푸시·외부 업로드는 수행하지 않았다.
