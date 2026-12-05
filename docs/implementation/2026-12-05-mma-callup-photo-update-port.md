# 2026-12-05 병무청 소집 사건 사진 후속 이식

상태: **사진 후속 반영 / 호환판 게임 화면 미검증**. 이 사진이나 생성·출처 계약을 수정·재생성·검증하기 전에 이 기록, [기존 소집 구현](2026-12-05-hok-ideological-update-port.md), [자산 기록](../assets/mma-callup-update-20261205/README.md), [편집 안내](../HOK_RUNTIME_SOURCE_LAYOUT.md)를 읽는다.

## 범위와 기준

사용자의 최신 원본 사진 반영 요청에 따라 **사건 DDS1개와 그 GFX의 출처 주석만** 선택 이식한다. 앞선 공산·파시즘/병무청 작업의 미커밋 변경을 보존한다. 소집 사건·선택지·90일/5회·인력·AI·현지화·지도·중점은 이번 변경 대상이 아니다. donor·설치 게임·RT56·사용자 설정은 읽기 전용이며 커밋·푸시·게시·패키징을 수행하지 않는다.

| 항목 | 이번 기준 |
|---|---|
| 호환판 | `feat/korean-focus-update-20260922@4578624bac41d8ae7db46aabb13e32ca5c38c27b`, 앞선 미커밋 구현 포함 |
| 원본 | `C:/hoi/hearts_of_korea`, `c67b3f58ce03fd8a2b40b6a279efdb9fa568f71c` 위 새 미커밋 그림·출처. 같은 HEAD라도 이전 선택 snapshot과 다름 |
| 설치 게임 | `Operation Postern v1.20.1.0.0fd1 (724a)`, 설치 metadata 관측. 새 실행 checksum이 아님 |
| RT56 | Workshop `820260968`, manifest `5733458096425594575`. descriptor·ACF와 기존 호환 item `3796816200`을 변경하지 않음 |
| 사용자 구성 | 기존 HOK 원본 + 원본용 영어 번역. RT56 검증 플레이셋으로 전환하지 않음 |
| 외부 증거 | `C:/hoi/test/hok-rt56-mma-photo-update-20261205-01/`. `baseline.json`, `repository-before.json`의16,006경로·크기·SHA-256과 `before/`의 선택 사본. 활성 source cache가 아님 |

앞선 읽기 확인에서는 donor와 포트가 모두 옛 행군 DDS `61d915e8…47e7ee5`였다. 이번 재확인에서는 donor가 `294a9e62…100efe3`으로 바뀌었으므로 같은 파일명이나 HEAD만 보고 이미 반영됐다고 판단하지 않았다. 이전 확인과 이번 변경은 다른 시점의 입력이다.

## 현재 사진과 연결

| 대상 | 이전 → 이번 선택 |
|---|---|
| `gfx/event_pictures/HOK_KOR/mma_callup/report_event_korean_war_march.dds` | 바닐라 보병 행군 → 성인 청년3명과 중앙 `입영통지서`를 그린 원본의 승인된 생성 그림. 147,968바이트·210×176 BGRA32·단일 프레임 유지 |
| DDS SHA-256 | `61d915e8aa0f55b1bf7196aae368a4f7d9aad4c017608e3b4c10df20247e7ee5` → `294a9e62ac518971c6d016bc8cead8171273d3b36ba3540a24e7d3c16100efe3` |
| `interface/HOK_KOR_mma_callup_event_pictures.gfx` | 원본의 교체 출처 주석1개 추가. 기존 sprite·texture 경로·등록 의미 유지 |
| GFX SHA-256 | `4028ed5ded83019a7e6ac0b06838e79ffe5f1b8dfc1684fe1337905b733a2014` → `1b1291a64b474a782807b16ad93c6b443e480a68820f62a8a68e7c5b51f99c14` |

표시 사건 `HOK_KOR_MMA.1`–`.5` 모두 기존 `GFX_HOK_KOR_mma_callup_event_march`를 계속 사용한다. 숨은 사건 `.11`–`.15`에는 그림이 없다. 파일명의 `korean_war_march`와 sprite 이름을 그대로 유지하되 새 중앙 그림을 바닐라 원본이나 실제 기록사진이라고 표시하지 않는다. 해당 이름은 안정된 경로/ID이며 현재 소재를 설명하는 출처 표기가 아니다.

원본의 도구는 `image_gen.imagegen`, 생성일은2026-12-05, 실제 모델 ID는 미노출이며 참조 이미지는 없었다. 선택 PNG·실제 prompt·변환 레시피와 해시는 [자산 manifest](../data/HOK_RT56_MMA_CALLUP_ASSET_MANIFEST.json)와 자산 기록에 보존한다. 중앙 소재는 AI 생성이며, 테두리·alpha·DDS header는 기존 Paradox 텍스처에서 보존한 부분이다. 기존 Paradox·HOK 기여와 새 생성/합성 기여를 구분한다. 이번 포트는 완성 DDS/GFX를 바이트 동일하게 복사하며 새 생성·재인코딩·재색칠을 하지 않는다.

## 편집 담당과 과거 기록

[사진 잠금](../../tools/hok_mma_photo_update_lock.json)과 [선택 입력](../upstream/hok-mma-photo-update-20261205/README.md)이 정확한2파일의 이전/현재 바이트와 출처를 소유한다. 기존 [도구](../../tools/upstream_ideological_update.py)의 사진 적용 경로를 통해 갱신한다. 기존35출력의 원본 계약·HOK88입력·영어10입력·옛 사진 capsule을 덮어쓰지 않고, 원래 출력 검증 뒤 이2파일의 확인된 후속만 적용한다. unknown 이전 파일을 허용하거나 기존 핀 불일치를 면제하지 않는다.

통합 원장은 이2행의 최종 해시와 후속 출처만 갱신하고 나머지 행을 보존한다. [소스 인덱스](../data/HOK_RT56_REFACTOR_SOURCE_INDEX.json)의 해당2행은 이전 출처를 이력으로 남기고 현재 사진 계약을 연결한다. 사건 파일과 기능 위치·중점475개 대응은 바꾸지 않는다. 자산 manifest의 옛 행군/바닐라 동일성 결과는 **이전 그림의 확인**으로 남기며 새 그림의 검사 결과로 재사용하지 않는다.

소비자→sprite→로컬 DDS의 관계·ID·치수는 같아 D12/D26과 항상 다크 Mermaid·파생물·갤러리를 유지한다. [표시 설명](../architecture/presentation-assets.md)에 현재 소재와 이력을 구분한다. 구조도 유지가 실제 게임 표시 성공을 뜻하지 않는다.

## 확인과 한계

필수 범위는2파일의 donor 동일성, GFX의 주석 외 token 보존,5표시 사건/5숨은 사건·단일 sprite·로컬 경로, DDS header/치수/alpha/기존 테두리 보존과 실제 크기 판독, 정확한 후속 재현·선조/변조 거부·원장2행, 기존 작업/외부 입력 보존 및 요구된 전체 정적 검사다.

| 확인 | 결과·증거 |
|---|---|
| 변경 전 생성 계약 | 기존 `--check`·`--ledger-check` 통과. 이번 `baseline.json`과 함께 보존 |
| 그림 직접 판독 | 외부 `artwork/report_event_korean_war_march.png`를210×176로 확인. 성인3명·중앙 입영통지서와 기존 프레임 판독. 실제 게임 UI가 아님 |
| 독립 소스·형식 | `audit/photo-source-review.json`:21 PASS /0 FAIL. 기존 선택 runtime 중 donor delta가 DDS/GFX2개뿐임을 확인.128바이트 header·36,960alpha·보호9,772픽셀 RGBA 유지, 불투명 내부27,188픽셀 RGB 교체. GFX의 주석 외 AST 유지 |
| 현재 포트 | `audit/photo-port-review.json`:24 PASS /0 FAIL. 완성 DDS/GFX의 donor 바이트 일치,5표시/5숨은 사건·단일 sprite·로컬 경로·RT56 충돌 부재, 유지 PNG/실제 prompt의 donor/생성 원본 일치 확인 |
| 사진 계약·원장 | `photo-contract-fixtures.json`:41계약 확인+무관1,624원장 행의 원시 바이트 확인, 총1,665 PASS /0 FAIL. 두 파일 선조/최종·멱등성·전35출력 preflight·알 수 없는/누락 입력·경로/출처/원장 변조 거부. runtime 쓰기는2개, 원장도 해당2행의 최종 해시·이유만 변경 |
| 과거 계약·조립 | `ideological-ancestor-fixtures.json`:149 PASS /0 FAIL. 기존 `--check`·`--ledger-check`와 December 양 검사·native 원장 검사 통과. 공통 조립227출력·12,609조각·0 stale |
| 독립 도구·인덱스 | `audit/photo-contract-index-review.json`:34계약/원장/인덱스+최종 도구 metadata2개, 총36 PASS /0 FAIL. 현재2행 출처/해시 갱신, 이전 소유권·원래 lock·기능 대응·summary 보존. 최초 검사기의 잘못된 행 수·dict 동등성 가정으로 나온30/4는 `audit/history/checker-assumption-correction.json`에 보존하며 제품 결함으로 분류하지 않음 |
| 전체 정적 | 이번 `validation-after.log`:12 PASS /0 WARNING /88 ERROR, exit1. `static-validation-comparison.json`은 선행 작업의 `hok-rt56-ideological-update-20261205-01/validation-after.log`와 오류 원문88개가 모두 같음을 확인(추가/제거0). 새 작업의 수정 전 전체 검사를 다시 실행했다고 하지 않음. 기존 입력 drift·중복 현지화 등의88오류를 수선하거나 전체 통과한 것이 아님 |
| 최종 보존 | `final-preservation-review.json`:시작16,006경로 기준 삭제0, runtime 변경이 DDS/GFX2경로와 정확히 일치. 나머지 게임 파일·원래 ideological lock·읽기 전용 외부 descriptor/metadata/설정 지문·Git HEAD 보존. 현재 수정문서의 누락 링크0. 소스/그림/계약 검사와 실제 게임 UI는 구분 |

`git -c core.whitespace=cr-at-eol diff --check`도 통과했다. 기존 CRLF 조각을 정규화하거나 전역 Git 설정을 바꾸지 않았다. 이 검사의 개행 안내는 별도 파일 변경이나 runtime 결함을 뜻하지 않는다.

실제 RT56 게임을 실행하거나 현재 플레이셋을 바꾸지 않았다. 원본의 실제 UI 확인은 donor의 소스·설정에 한정되며 호환판의 C0/C1 화면·로드 우선순위·저장 검증을 대신하지 않는다. 게임 동작·저장 형식은 이번 사진 변경으로 수정하지 않았다.

기존 `tools/__pycache__/`의21파일·1,088,888바이트는 **정리 미결**로 보존한다. 새 helper·사본·미리보기·검사 보고서는 외부 작업 경로만 사용한다. 기존 아카이브·source cache·이전 외부 증거를 이동하거나 덮어쓰지 않는다.
