# 2026-12-11 계속개발 AI 아이콘 이식

**후속 원화 위치 변경:** 이 문서의 원화·선택 입력·검사 당시 경로는 이식 당시의 이력이다. 현재 원화의 읽기·보관·재생성·검증 전에는 [외부346파일 이관 기록](2026-12-11-artwork-source-relocation.md)을 읽는다. PNG345개와 고정README는 새 외부 `sources/`에서 같은 해시로 읽으며 기존1120개 선택 record·runtime385DDS/GFX·콘텐츠는 유지한다. 이식 당시 결과를 원화 이관 후 검사 결과로 합산하지 않는다.

상태: **구현 반영·범위별 정적 확인 통과 / 전체 정적 26 PASS·0 WARNING·88 ERROR / RT56 실제 게임 화면 미검증**. 전체 validator는 exit1이며 전체 통과가 아니다. 계속개발 아이콘·소비자 참조·선택 이미지·생성·역변환·원장을 검토·수정·재생성·검증하기 전에 [선택 입력과 출처](../upstream/hok-continuation-icons-20261211/README.md), [편집 안내](../HOK_RUNTIME_SOURCE_LAYOUT.md), [표시 구조](../architecture/presentation-assets.md)를 읽는다. 이 기록은 원본의 실행 결과와 이번 포트의 확인 결과를 구분한다.

## 범위와 기준

사용자의 원본 업데이트 반영 요청에 따라 최신 커밋의 그림 교체를 선택 이식한다. 기존 콘텐츠 385개의 `icon`/`picture`와 그 연결만 바꾸며 원본의 게임 코드 전체를 복사하지 않는다. 커밋·푸시·정리·패키징·업로드와 사용자 설정 변경은 수행하지 않는다.

| 항목 | 이번 관측·역할 |
|---|---|
| 호환판 | `C:/hoi/hearts_of_korea_Road_to_56`, `feat/korean-focus-update-20260922@6c2bbe29e08ef9038089f0ac0a556afd8733abe3`, 시작 작업 트리 clean |
| 원본 | 읽기 전용 `C:/hoi/hearts_of_korea`, `feat/korean-focus-expansion-ai@7559fbe568bce3cd2f23c95df81087319e2a6c1c`, clean. 이전 잠수함 이관 커밋 `9064e1b` 다음의 그림 업데이트 |
| RT56 | Workshop `820260968`, manifest `8476489809038358872`. 읽기 전용 28,862파일의 작업 전 지문을 보존 |
| 설치 게임 | launcher metadata `Operation Postern v1.20.2.0.25c1 (1ca0)` / rawVersion `1.20.2.0`. 새 실행의 checksum이 아님 |
| descriptor·선택 구성 | 기존 호환판 item `3796816200`·`1.19.*`·의존성 유지. 현재 선택은 원본 HOK+greatest+anime+Korean names이며 C0/C1이 아님. 설정·플레이셋을 변경하지 않음 |
| 유지 입력 | `docs/upstream/hok-continuation-icons-20261211/`. 원본 선택 입력·PNG·실제 prompt와 포트 선조/후속·콘텐츠 대응을 구분 |
| 생성 담당 | `tools/upstream_continuation_icons.py`, `tools/hok_continuation_icons_lock.json`. 기존 source pin·과거 lock·manifest baseline을 보존하는 정확한 말단 후속 |
| 외부 작업 자료 | `C:/hoi/test/hok-rt56-continuation-icons-20261211-01/`. 기준선·helper·미리보기·검사 보고서. 활성 source cache·공개 패키지가 아님 |

`baseline.json`·`repository-before.json`은 시작 16,233파일과 원본 선택 1,120파일의 크기·SHA-256 및 Git 상태를 기록한다. `environment-before.json`·`host-fingerprint-before.json`은 descriptor·사용자 구성·호스트 파일을 읽은 관측이다. 첫 환경 수집은 외부 출력 권한 때문에 저장 전에 실패했으며 승인된 외부 경로 쓰기로 다시 수집했다. 이를 게임 소스 결함이나 성공한 첫 검증으로 기록하지 않는다.

## 반영 내용과 소유권

| 대상 | 처리·기대 의미 |
|---|---|
| 중점 207개 | **changed**. 기존 ID·효과·기간·선행·배치·AI를 유지하며 등록 조각의 그림만 전용 `GFX_HOK_KOR_ai_*`로 연결 |
| 국민정신 116개 | **changed**. 기존 수치·등급·적용 경로를 유지하고 전용 picture로 연결 |
| 결정 51개·분류 11개 | **changed**. 기존 비용·조건·기간·재사용·AI와 UI 구조 유지. 전용 32×32 행/51×40 분류 DDS 사용 |
| 원본의 유지 24개 | **intentionally retained**. 중점 3·정신 7·결정 14개. CNDP 지역 결정 13개와 승인된 기존 그림 등은 새 그림에 일괄 대체하지 않음 |
| 기존 HOK·RT56·바닐라 공유 이미지/등록 | **intentionally retained**. 기존 DDS·sprite 바이트를 보존하고 새 등록을 별도 파일에 추가. 원작·공유 소비자를 전역 덮어쓰지 않음 |
| 광택 호스트 경로 | **changed**. donor 전용 광택 경로 414곳을 기존 포트의 바닐라 공용 경로로 적응. 두 실제 payload가 바이트 동일함을 확인. 원본 GFX·해시는 별도 유지 |
| 번역·지도·장비·초상·사건 그림·밸런스 | **excluded**. 이번 원본 delta에 해당 변경이 없으며 포트의 기존 한국어/영어·RT56 병합·ID 이관을 유지 |
| 게임 화면과 상태별 표현 | **unresolved**. C0/C1 냉간 실행의 잠김·가용·진행·완료·광택, 국민정신과 결정의 실제 UI는 이번 소스/정적 확인과 별도 |

새 runtime은 **DDS 385개+GFX 1개**, 새 sprite는 일반/광택 합계 **592개**다. 원본 DDS는 바이트 동일한 `ASSET_COPY`, 전용 GFX는 기록된 경로 적응을 포함한 `ADD`로 분류한다. 기존 40개 runtime의 분류·호스트 소유권은 유지하고 해당 그림 참조만 후속으로 병합한다. 372개 기존 편집 조각·13개 직접 정의를 수정하며 공통 assembler가 27개 기존 출력을 만든다. `src/runtime_manifest.json`의 순서·baseline과 과거 227출력/12,609조각 계약은 바꾸지 않는다.

선택 PNG 341개와 보조 편집 입력 4개는 capsule의 원본 상대 경로에 보존한다. 실제 prompt·generation tool·참조 이미지·선택 원본·DDS·등급 배지 이력은 원본 manifest에서 추적한다. AI 원화와 기존 정확 배지·테두리 등의 기여를 구분하며 과거 합성물의 크레딧을 새 생성 출처로 바꾸지 않는다. 원본 manifest의 9064e1b는 제작 시작 기준, 이번 가져온 7559fbe는 확정 출처다. 원본의 1.20.2 대표 화면 확인은 포트의 검증 결과가 아니다.

## 편집·재현 입구

| 명령 | 범위 |
|---|---|
| `python -B tools/upstream_continuation_icons.py --apply-sources` | 알려진 선조/후속 전체 사전 확인 뒤 편집 입력·직접 정의·새 자산만 반영. 조립 출력 직접 편집 금지 |
| `python -B tools/build_runtime.py --write` → `--check` | 기존 manifest로 해당 27개 출력 조립·현재 전체 조립 일치 확인 |
| `python -B tools/upstream_continuation_icons.py --check` | 현재 실제 바이트·소비자·sprite/DDS·선택 입력과 정확한 그림 변경 확인 |
| `python -B tools/upstream_continuation_icons.py --ledger-apply` → `--ledger-check` | 해당 40개 기존 행과 386개 신규 자산의 출처·분류·최종 해시 반영·확인 |

기존 writer는 이번 후속을 통과하거나 알 수 없는 입력을 거부해야 하며 과거 바이트가 현재 파일처럼 보이도록 일반 읽기를 바꾸지 않는다. native 이관의 역사 재구성에는 이 작업으로 바뀐 정확한 그림 참조만 한정 역변환한다. 기존 snapshot·잠금·선조를 새 출력에 맞춰 바꾸거나 해시 검사를 완화하지 않는다.

## 실제 확인과 남은 항목

필수 정적 범위는 385개 콘텐츠의 편집 원본→출력→sprite→DDS·광택/마스크 공급자, 24개 유지·기존 이미지 보존, 대상 외 토큰·영어/한국어·효과·배치 보존, 정확한 생성·역변환·원장·변조 거부, 호스트/원본/설정 보존과 요구된 전체 validator다. 실제 실행·UI·효과·저장 성공은 정적 통과에서 추론하지 않는다.

| 확인 | 이번 실제 결과·외부 증거 |
|---|---|
| 반영·조립 | `--apply-sources`: 편집 입력 385개 반영. 기존 assembler: **227 outputs / 12,609 fragments / 27 regenerated**. 새 자산은 DDS 385개·GFX 1개. 조립 출력을 독립 편집하지 않음 |
| 현재 raw·출처·native 원장 | 새 `--check`·`--ledger-check`, 기존 `build_integration_manifest.py --check --refactor-only`, `upstream_submarine_history.py --ledger-check` 모두 exit0. `icons-final-*.log`에 보존 |
| 독립 최종 이미지·소비자 | `independent-artwork-compat.json`: **3,195 PASS / 0 FAIL**. 모든 DDS의 donor 동일성·치수·알파·592 sprite·414 광택 경로 적응·89 배지 영역·345 PNG·341 실제 생성 기록·40 출력의 그림 외 순서 있는 토큰 보존, 기존 자산·유지 24개·호스트 충돌 부재·GUI 경계를 확인 |
| 실제 크기 정적 판독 | `visual-review.json`·`artwork-review/`의 8개 시트로 385개 전체를 확인. 중심 소재·분야색·단계·투명 여백과 32×32/51×40 치수를 판독. 게임 UI·광택 애니메이션 확인이 아님 |
| 독립 후속·거부·보존 계약 | `independent-successor-contracts.json`: **2,720 PASS / 0 FAIL**. 426 출력 멱등성·변조 거부, 기존 40 출력 역변환·말단 호출, 잘못된 소비자/게임플레이 변경 거부, 뒤쪽 손상·누락·비파일·자산 충돌 시 쓰기/디렉터리 생성 0을 확인. 쓰기 실패 시험은 메모리 객체에서 수행했으며 실제 저장소를 변조하지 않음. 검사 전후 798개 소스/runtime과 도구·lock 해시 보존 |
| 원장·소스 인덱스 | 원장 **1,626→2,012행**, 기존 40행의 그림 후속만 변경·386행 추가. DDS `ASSET_COPY`·GFX `ADD`, 다른 행/출처 필드 보존. 소스 인덱스 **1,561→1,947행**, 기존 40개 소유자 후속·386개 자산 추가, 기존 2,207개 기능 위치·과거 기준과 영향 밖 1,521행 보존 |
| 과거 60/29 아이콘 보존 | `icons-legacy-preservation.json`: **463 PASS / 0 FAIL**. 이전 중점 60·정신 29개의 참조 대응, 89 payload·3 registry·149 sprite와 전체 40개 pre-art 출력의 정확한 역변환 확인. 기존 전체 중점 검사 실행은 `00_defines.lua`의 현재 host/schema drift에 막혔으며 이 별도 보존 검사로 전체 통과를 주장하지 않음 |
| 최종 범위·외부 보존 | `final-preservation-review.json`: **18 PASS / 0 FAIL**. 기존 runtime 변경 40·추가 386·편집 조각 변경 372와 일치, 기존 파일 삭제 0. RT56 28,862파일·선택 donor 1,120파일·descriptor/설정·기존 잠금·manifest·Git HEAD 보존. 기존 시험 cache 21개도 바이트 동일 |
| diff·줄끝 | `git -c core.whitespace=cr-at-eol diff --check` exit0. 새 capsule·GFX는 `.gitattributes`의 `-text`, 새 도구/lock은 LF로 고정. 기존 혼합 줄끝이나 전역 Git 설정을 정규화하지 않음 |
| 전체 validator | `validation-after.log`: **26 PASS / 0 WARNING / 88 ERROR, exit1**, 310.44초. 새 이미지/출처 2게이트와 전체 조립·native 재구성 통과. 이전12월10일은24 PASS/88 ERROR이며 이번 수정 직전 동결·재실행 기준선이 아님. `validation-error-review.json`은 ERROR행78개 원문 일치·10개 문구 차이를 분류:9개는 기존 host/schema gate의 첫 바닐라 불일치 경로가 `launcher-settings.json`→`common/defines/00_defines.lua`로 바뀜,1개는 기존 교리 gate의 실제 source SHA 변경. 설치1.20.1→1.20.2 관측과 구분해 기록하며 동일한 오류 집합·신규 오류0·전체 통과라고 하지 않음. 새 아이콘 gate 오류는0개 |
| RT56 로드·UI·효과·저장 | **미실행**. 현재 사용자의 원본 플레이셋을 전환하지 않았고 이번에 게임·사용자 설정·저장을 쓰지 않음. 원본의 1.20.2 대표 UI는 donor의 결과로만 보존 |

독립 이미지 검사의 최초 한 실패는 `effectFile = "gfx/FX/buttonstate.lua"`를 실제 `.lua` 파일로 가정한 검사기 문제였다. 설치 바닐라의 동일 논리 선언과 실제 `buttonstate.shader`·`buttonstate.fxh` 공급자를 확인한 뒤 검사기를 고쳤으며 최초 결과는 `audit-history/`에 남겼다. 새 생성 출처 검사의 최초 실패도 원본 90기록의 `generation_tool`과 251기록의 `tool` 필드 차이를 단일 필드로 읽은 가정 때문이었다. 실제 두 필드의 도구 값·prompt·날짜·PNG 해시를 확인하도록 고쳤으며 원본·그림·생성 기록은 바꾸지 않았다. 이 최초 실패를 게임 결함이나 처음부터 통과한 검사로 합산하지 않는다.

게임을 완전히 재시작한 C0/C1 구성의 잠김·가용·진행·완료·광택, 국민정신과 결정의 상태별 표시·번역 덮어쓰기·로드 우선순위는 미검증이다. 효과·기존 저장·DLC·장기 진행·멀티플레이 성공도 이번 이미지/계약 정적 검사로 보장하지 않는다. 이번 범위에 새 영구 ID·수치·저장 마이그레이션을 추가하지 않았다는 소스 확인과 실제 실행의 성공은 별개다.

기존 `tools/__pycache__/` 21파일·1,088,888바이트는 **정리 미결**로 보존한다. 새 bytecode·시험·미리보기·보고서는 저장소에 만들지 않으며 기존 cache·아카이브·게임·Workshop·원본·사용자 설정은 읽기 전용으로 유지한다.

## 구조 문서

D12/D26의 콘텐츠→sprite→로컬 payload·공유 호스트라는 관계와 D08/D20/D22의 선택 입력→정확한 후속→원장·역변환 관계는 유지한다. 새 전용 등록과 선택 입력은 기존 노드의 사례이며 게임 호출·scope·초기화 관계를 바꾸지 않는다. 관련 설명에서 현재 소유자·경로를 연결하고 **38개 Mermaid 정본·항상 다크 파생물·갤러리·manifest는 유지**, 렌더하지 않는다. 구조도 유지는 실제 게임 표시 검증이 아니다.
