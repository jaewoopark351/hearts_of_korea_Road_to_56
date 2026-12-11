# 런타임 소스와 편집 원본 안내

**2026-12-11 원화 입력 위치:** 같은 `upstream_continuation_icons.py`의 고정 외부mapping이 원본PNG345개·README1개만 `C:/hoi/test/hok-rt56-artwork-20261211-01/sources/`에서 읽는다. 해당 원화·소스 읽기·잠금·재생성·검증 전에는 [현재 이관·실제 확인 상태](implementation/2026-12-11-artwork-source-relocation.md)와 [보관 스킬](skills/hok-rt56-artwork-source-storage/SKILL.md)을 읽는다. 기존1120개 source record·snapshot ID·해시와 runtime출력·조각·manifest는 그대로며 외부 입력 누락은 명시적으로 실패한다.

**2026-12-11 AI 아이콘 후속:** 기존372편집 조각·13직접 정의에서385개 그림 참조를 바꾸고 공통 조립으로27출력을 만든다. DDS385개와 전용 GFX1개는 별도 추가다. 관련 입력·출력·생성·원장을 검토·수정·재생성·검증하기 전에 [현재 소유권·검증](implementation/2026-12-11-continuation-ai-icons-port.md), [선택 입력](upstream/hok-continuation-icons-20261211/README.md)을 읽는다. `upstream_continuation_icons.py`·`hok_continuation_icons_lock.json`이 정확한 말단 후속을 소유하며 과거 잠금·manifest baseline·게임플레이·언어·지도는 유지한다.

**2026-12-10 잠수함 시작 이력 후속:** 한국 시작 기술·초기 설계, 공용 증원 effect, 편집 조각006·008과 관련 생성·원장을 검토·수정·재생성·검증하기 전에 [현재 소유권·확인 범위](implementation/2026-12-10-korean-submarine-history-port.md)와 [선택 입력](upstream/hok-submarine-history-20261210/README.md)을 읽는다. `upstream_submarine_history.py`·`hok_submarine_history_lock.json`은 lore 다음의 정확한 두 조각·두 출력 후속을 소유한다. 기존 공통 manifest baseline·이전39lock·100척 OOB와 중복 guard는 유지하며 시작 기술·설계는 history에서, 함선 증원은 기존 startup 경로에서 처리한다. 실제 게임 UI·새 게임 진행은 이 문서 보완으로 검증되지 않는다.

**2026-12-09 해군 서사 후속:** `kor_events.5.d`와 생성·원장을 검토·수정·재생성·검증하기 전에 [한영 의미·소비자·확인 범위](implementation/2026-12-09-korean-submarine-lore-port.md), [선택 입력](upstream/hok-submarine-lore-20261209/README.md)을 읽는다. 기존 KO/EN `korea_event`의 본문2조각·header2조각을 편집하고 공통 조립으로2출력을 만든다. `upstream_submarine_lore.py`·`hok_submarine_lore_lock.json`이100척 후속 이후의 정확한 lore/raw/historical·원장2행을 소유한다. 과거38lock·manifest baseline·100척 및 모든 gameplay는 보존하며 donor의 공통 한국어 본문을 영어 출력에 복사하지 않는다.

**2026-12-09 시작 잠수함100척 후속:** 증원 OOB2개·공용effect와 그 생성 계층을 검토·수정·재생성·검증하기 전에 [현재 수량·지급/저장·확인 범위](implementation/2026-12-09-korean-submarine-reinforcement-port.md)와 [선택 입력](upstream/hok-submarines-100-20261209/README.md)을 읽는다. 세 파일은 공통 manifest 밖의 직접 정의이며 `upstream_submarine_update.py`·`hok_submarine_update_lock.json`이 December 선행 뒤의 정확한100척 후속·역변환·원장3행을 소유한다. 기존16출력의 잠금·source·선조를 바꾸지 않는다. eligible/granted·일반/중견국/강대국×MTG/legacy·모항848·RT56공유 장비는 유지하며 조립 manifest·baseline·다른 후속 계층은 그대로다.

**2026-12-06 만주 영어 설명 후속:** 만주 후속24설명이나 생성·역변환·원장을 수정/검증하기 전에 [명시 승인 범위와 소유권 기록](implementation/2026-12-06-manchurian-english-alignment.md) 및 [선택 입력](upstream/hok-english-manchurian-alignment-20261206/README.md)을 읽는다. `english_manchurian_alignment.py`·별도 lock은 영어 대상 주 suffix만 제거하는 정확한 말단 후속이며 기존2조각→1출력·원장1행을 소유한다. 과거 source/lock·한국어·실제 주 조건은 유지한다.

**Yamato 한 키 후속:** `KOR_revenge_yimjin_desc`를 수정·재생성·검증하기 전에 [별도 영어 의미 검토](implementation/2026-12-06-yamato-english-review.md)를 함께 읽는다. 기존 r1 prose 잠금/영어 source를 교체하지 않고 `english_prose_review.py`·`hok_english_prose_review_lock.json`이 최종 한 키와 같은 편집 조각의 후속을 소유한다.

**2026-12-06 문구 후속:** 공산·파시즘 제목/왕정 설명의4현지화 출력을 수정·재생성·검증하기 전에 [후속 기록](implementation/2026-12-06-hok-prose-update-port.md)과 [선택 입력](upstream/hok-prose-update-20261206/README.md)을 읽는다. 기존14조각에서 조립하며 `upstream_prose_update.py`·`hok_prose_refresh_lock.json`이 영어 정렬 다음의 정확한 후속/역변환·원장4행을 소유한다. 기존2026-10-03의 prose lock·과거 baseline과 구분하고 보존한다.

**병무청 사진 후속:** 사건 사진 DDS와 출처 GFX를 수정·재생성·검증하기 전에 [입영통지서 그림 이식](implementation/2026-12-05-mma-callup-photo-update-port.md)과 [선택 입력](upstream/hok-mma-photo-update-20261205/README.md)을 읽는다. 기존35출력·과거핀을 보존한 뒤2파일만 정확한 후속으로 적용하며, 현재 사진은 옛 바닐라 행군 그림과 다르다.

**2026-12-05 공산·파시즘 후속:** 보상·정신·소집·표시·그림과 생성 담당을 수정하거나 검증하기 전에 [후속 구현 기록](implementation/2026-12-05-hok-ideological-update-port.md)과 [선택 입력](upstream/hok-ideological-update-20261205/README.md)을 읽는다. 보상6개·기존정신4개·현지화16출력은 기존 조각에서 조립하며 원본의 분할 정신파일을 aggregate와 함께 복사하지 않는다. 신규14직접 파일과52정의를 소스 인덱스에 추가했다. `upstream_ideological_update.py`는 December 다음의 정확한 후속 출력·역변환·원장 소유자다. 과거 baseline과 source pin은 유지한다.

**2026-12-05 콘텐츠 후속:** 병기창·시작 잠수함·변경된 중점 보상/이력/강대국 callback을 수정·재생성·검증하기 전에 [후속 구현 기록](implementation/2026-12-05-hok-december-update-port.md)과 [선택 입력](upstream/hok-december-update-20261205/README.md)을 읽는다. 공통 조립227출력·12,609조각은 유지하며,13개 신규 직접 파일과22개 정의의 대응을 소스 인덱스에 추가했다. 기존 `baseline_sha256`는 리팩터링 선조이므로 새 콘텐츠에 맞춰 갱신하지 않는다. 강대국 callback은 기존 writer와 `upstream_december_update.py`의 정확한 후속 변환 소유이며 직접 출력 편집 대상이 아니다.

2026-12-03, Asia/Seoul. 원본 HOK와 편집 구조를 맞춘 뒤의 안내다. **런타임 텍스트·조각·도구·생성 담당을 수정하기 전에** 이 문서와 [구현·실제 검증 기록](implementation/2026-12-03-donor-aligned-refactoring.md)을 읽는다. [계획](plans/2026-12-03-project-refactoring-plan.md)의 원복 직후 상태와 후속 구현을 구분하며, 현재 요청의 작업 모드는 [AGENTS.md](../AGENTS.md)를 따른다.

## 편집할 위치 찾기

기능의 기존 ID 또는 게임 파일 경로를 찾고 [원본·호환판 대응 인덱스](data/HOK_RT56_REFACTOR_SOURCE_INDEX.json)를 확인한다. 중점·결정·scripted effect/trigger·사건은 `feature_correspondence.features[].id`에서 현재 `compat_editable`과 원본 `donor_candidates[].editable`을 직접 대조한다. 이 표는5개 DB의2,133개 실제 정의 위치를 다루며, 같은 ID의 반복 정의는 위치를 따로 기록한다. 원본 대응이 없는 항목은 이유를 따른다.

파일 단위로는 `files[].original_path`, `runtime_outputs`, `editable_source`를 확인한다. `original_path`는 리팩터링 이전 호환판 경로이며, 실제 게임 파일과 편집 위치는 해당 행의 현재 관계를 따른다. 생성 출력의 맨 위 헤더 필드나 shortcut을 기능 ID로 세지 않는다.

| 구분 | 실제 편집 위치 | 게임에 전달할 위치 |
|---|---|---|
| `generated` | [runtime manifest](../src/runtime_manifest.json)의 해당 `path`에 연결된 `parts` | 같은 항목의 기존 엔진 출력 경로 |
| `native_definition_sources` | 인덱스의 `editable_source.paths`에 있는 개별 정의 파일 | 같은 파일. 예전 파일에는 등록 껍데기·첫 정의가 남을 수 있음 |
| 단일 책임으로 유지한 항목 중 생성 담당이 있는 파일 | `prior_writer`의 담당 도구·고정 입력과 해당 기능의 구현 기록 | 기존 생성 출력. 작은 파일도 직접 편집 대상으로 가정하지 않음 |
| 직접 정의·자산·전역 테이블로 유지한 항목 | 인덱스에 기록한 직접 파일 또는 해당 입력·담당 도구 | 기존 엔진 경로와 참조 계약 |

조립 대상의 편집 원본은 `src/runtime/common/`, `core/`, `presentation/`에 둔다. 생성 출력을 직접 수정하면 원본과 출력이 달라진다. 새 조각을 수정한 뒤에는 공통 조립 도구로 출력에 반영한다. 검색 결과의 원본과 출력은 서로 다른 역할이다.

## 원본과 맞춘 부분과 필요한 차이

공통 HOK의 폴더 깊이·파일 이름·역할명·분할 방식은 실제 원본을 우선 따른다. 중점은 트리 경로 바로 아래의 `<번호>_focus_<ID>/`에서 `registration`, `prerequisite`, `available`, `completion_reward`, `ai_will_do` 등을 찾는다. 원본에 없는 중간 트리 폴더나 별도 AI 역할 이름을 추가하지 않는다. 번호는 현재 선언 순서에 따라 달라질 수 있으며 기능 ID가 대응의 기준이다.

독립적으로 등록할 수 있고 기존 생성 담당이 없는 정의는 원본의 개별 파일 이름에 맞췄다. 기존 RT56 writer·후속 처리·고정 출력 계약이 있는 정의는 같은 의미의 원본 역할·이름을 편집 조각에 사용하고 엔진 출력을 보존했다. 각 예외는 인덱스의 `prior_writer`, `reason`, 원본 편집 위치에서 확인한다.

한 정책의 종속 조건·표식이나 한 명령의 대상·매개변수는 함께 관리한다. 원본의 새 콘텐츠·helper ID를 가져와 현재 동작을 바꾸지 않으며, 기존 inline 처리는 대응 위치와 함께 유지한다.

영어·한국어는 호환판의 기존 실제 본문을 각각 보존한다. 원본의 두 채널 한국어 공통 본문 정책을 이식하지 않는다. `sound/r56_vo_Korean.asset`의 RT56 category/schema와 HOK 음성 병합도 단일 출력 계약을 유지한다. 지도·그림·모델·음원 바이너리는 기존 위치와 바이트를 유지한다.

## 조립 도구

공통 도구의 경로와 주요 API는 원본 HOK를 따른다.

| 경로 | 역할 |
|---|---|
| [build_runtime.py](../tools/build_runtime.py) | 기본 읽기 전용 확인과 명시적인 출력 갱신 CLI |
| [paths.py](../tools/runtime_sources/paths.py) | 허용 상대 경로·확장자·저장소 이탈·symlink/junction 검사 |
| [manifest.py](../tools/runtime_sources/manifest.py) | 선언 형식·중복·누락·미등록 조각과 순서 검증 |
| [assembler.py](../tools/runtime_sources/assembler.py) | `assemble(root, manifest_path)`로 모든 입력을 읽고 순서대로 바이트 결합 |

저장소 루트에서 사용하는 명령은 다음과 같다. 실행은 해당 요청의 모드와 범위에서 허용됐을 때만 수행한다.

```powershell
python -B tools/build_runtime.py --check
python -B tools/build_runtime.py --write
```

기본 모드는 `--check`이며 파일을 쓰지 않는다. `--write`는 입력·경로와 현재 출력의 비교를 마친 뒤 달라진 등록 출력만 쓴다. 여러 파일 쓰기 중 OS 실패까지 일괄 롤백하는 기능은 아니다. 게임 실행에 필요한 파일은 저장소에 남아 있으므로 게임 시작 자체에 Python이 필요하지 않다.

`.part`는 부분 문법을 포함할 수 있다. 조립은 manifest의 순서대로 **원래 바이트를 연결**하며 파싱·정렬·재직렬화·중복 키 제거를 하지 않는다. 필요한 개행·BOM·locale header·주석·반복 명령은 편집 원본이 가진다. 파일명 정렬로 manifest 순서를 대체하지 않는다. `.gitattributes`의 조각·출력 줄끝 규칙도 함께 유지한다.

## RT56 생성 도구와 과거 계약

기존 `tools/*.py`는 명령·import 입구로 유지한다. 내부 코드 위치는 [도구 소스 인덱스](../tools/hok_rt56/module_index.json)의 원래 경로·심볼·책임을 따라 찾는다. `tools/hok_rt56/`의 책임별 Python 소스는 기존 입구의 같은 namespace에 순서대로 구성하며 각 파일을 독립 import API로 취급하지 않는다.

기존 writer의 읽기·source pin·lock·preflight·raw 출력 검사는 유지한다. 새 원본이 기존 출력 계약과 달라진 상태에서 과거 생성 명령이 편집 내용을 무시하거나 덮어쓰지 않도록, [명시된 쓰기 경계](../tools/hok_rt56/runtime_guard.py)는 등록된 원본과 출력의 기준을 확인하고 명확하게 거부한다. 표준 `Path`를 바꾸거나 현재 읽기를 과거 바이트로 전역 투영하지 않는다.

조각을 편집했다면 `build_runtime.py --write`와 `--check`로 반영한다. 이후 기존 게임 내용 자체를 바꾸는 작업은 해당 기능의 과거 출력 계약 전환과 별도 검증을 함께 다룬다. 조립 일치가 기존 source pin·게임 의미·UI·효과·저장 검증을 대신하지 않는다.

## 개별 정의 이관과 원장

[개별 정의 이관 기록](data/HOK_RT56_NATIVE_SOURCE_TRANSITIONS.json)은 기존8개 파일의 정의를51개 실제 엔진 파일로 나눈 구조 변경과 원래 바이트를 재구성하는 위치를 기록한다. 기존 ID·정의 본문·순서를 보존하고 RT56·바닐라의 새 정확 경로 충돌을 확인했다. 이는 새 기능 추가나 기존 저장 호환의 증거가 아니다.

이관 후 통합 원장은 기존 HOK source 행과 출처를 유지하면서 여러 출력 경로·해시를 연결한다. 현재 이관 범위의 원장을 명시적으로 확인·갱신하는 명령은 다음과 같다.

```powershell
python -B tools/build_integration_manifest.py --check --refactor-only
python -B tools/build_integration_manifest.py --refactor-only --apply
```

이 경로의 재구성은 등록된 개별 정의 이관을 원장에서 추적하기 위한 제한된 처리다. 원본의 source hash를 바꾸거나 다른 생성기·검사의 읽기를 대신하지 않는다. 개별 정의의 게임 내용을 이후 변경한다면 그 변경의 소유권·원장·기존 보존 기준 전환도 해당 작업에서 명시적으로 다룬다.

## 수정 후 기록할 것

기능 ID → 원본 편집 위치 → 호환판 편집 위치 → 생성 담당 → 게임 출력의 대응을 갱신한다. 경로·역할·분리 방식이 다르면 필요한 이유를 기록한다. 조각 이동·도구 이동과 실제 엔진 등록 파일 분리의 검증을 구분하고, 화면·효과·정상 진행·저장 확인은 각각 실제 관측 범위만 보고한다.

- 현지화·표식/변수 표시 경로를 검토·변경할 때는 [현지화 스킬](skills/hok-rt56-localisation-review/SKILL.md)과 [변경 영향 절차](HOK_CHANGE_COVERAGE_REVIEW.md)를 읽는다.
- 실제 지리 참조를 검토·변경할 때는 [주 참조 스킬](skills/hok-rt56-state-reference-review/SKILL.md)과 기존 ID·분할 대응 계약을 읽는다.
- 생성 담당·호출 관계를 바꿀 때는 [구조 목차](architecture/README.md)와 [생성 설명](architecture/source-and-generation.md)을 읽는다.
- 외부 입력·과거 자료를 다시 사용할 때는 [개발 자료 안내](HOK_DEVELOPMENT_ARTIFACT_ARCHIVE.md)를 읽는다. 활성 source cache는 고정 입력이며 시험 출력이 아니다.

이번 기준 사본·검사·보고서는 `C:\hoi\test\hok-rt56-aligned-refactor-20261203-01\`에 있다. 원복 전 자료와 이번 소스·실행 결과를 구분한다. 기존 저장소 캐시는 미결 정리로 보존하며 릴리스가 별도로 승인되면 개발 원본·도구·시험 자료를 제외한 명시적 런타임 목록으로 패키지를 준비한다. manifest는 조립 목록이며 전체 공개 패키지 목록이 아니다.

## 2026-12-05 영어 표현 정렬 후속

일반판과 같은 원문을 쓰는 영어의 정렬123값을 수정·재생성·검증하기 전에는 [영어 정렬 구현](implementation/2026-12-05-english-alignment.md)과 [유지 입력](upstream/hok-english-alignment-20261205/README.md)을 읽는다. `tools/english_alignment.py`와 `tools/hok_english_alignment_lock.json`이 정확한 이전/최종 영어를 검사한다. 조립 대상10출력의21조각은 기존 경로에서 편집·조립하고 직접 출력5개도 같은 후속 계층으로 재현한다. 과거 lock·capsule과 manifest의 baseline은 보존한다. 출력만 수동 수정하거나 기존 source pin을 바꾸는 것으로 이 정렬을 우회하지 않는다. 실행 입구·언어·지리·gameplay 계약은 그대로이며 최신 UI 결과는 별도 미검증이다.
