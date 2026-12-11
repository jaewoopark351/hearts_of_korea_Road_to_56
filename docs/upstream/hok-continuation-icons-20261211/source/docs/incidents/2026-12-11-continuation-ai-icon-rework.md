# 계속개발 추가 아이콘 AI 재제작 구현 기록

2026-12-11 (Asia/Seoul). **이미지 제작·통합 완료 / 정적 검사·1.20.2 대표 UI 확인**. 사용자가 [계획](../HOK_CONTINUATION_AI_ICON_REWORK_PLAN.md)의 문서화 후 별도로 구현을 요청했다. 이 기록은 최초 문서화·이전 세대의 그림과 이번 실제 제작·통합·검증을 구분한다. 커밋·푸시·업로드는 하지 않았다. 전체 분기·모든 표시 상태와 장기 호환성까지 완료했다는 뜻은 아니다.

## 기준과 보호 범위

- 작업 소스: `C:\hoi\hearts_of_korea`, branch `feat/korean-focus-expansion-ai`, HEAD `9064e1b565b4062f957799db781ba04900d2b3e2`. 시작 시 앞선 README·제작 방침·AI 계획 문서 변경을 보존했다.
- 원작 비교 소스: `C:\Program Files (x86)\Steam\steamapps\workshop\content\394360\2898629778`, 읽기 전용. 현재 설치본과 비교해 새로 상속한 바닐라 콘텐츠와 이름을 바꿔 복원한 원작 콘텐츠를 제외한다.
- 작업 초기 설치 자료상 버전: Operation Postern `1.20.1.0.0fd1 (724a)`, Steam build `26921304`. 후속 1.20.2 변경과 실행 체크섬은 플레이셋·시점별로 아래 별도 기록한다. descriptor의 `1.19.*`를 이번 그림 작업에서 호환성 수정으로 바꾸지 않았다.
- 외부 작업·증거 기준: `C:\hoi\test\ai-icon-rework-20261211-01\`. `pipeline/baseline-file-hashes.json`에 작업 시작 시 저장소 15,968파일·260,008,499바이트와 원작 Workshop의 관련 447파일·13,628,545바이트 목록·해시를 보존했다. 앞선 문서 3개의 작업 상태를 별도로 구분한다.

원작과 공유된 파일을 덮어쓰면 원작 중점·기업 그림·별도 UI 카드·주 수정치까지 함께 바뀔 수 있다. 따라서 이번 통합은 **기존 텍스처·sprite를 보존하고, 추가 콘텐츠의 이미지 필드만 새 전용 파일·sprite로 연결**한다. 게임플레이 ID·효과·수치·기간·조건·AI·현지화·배치·지도는 유지한다. 구조도 D12의 소비자→sprite→텍스처 관계와 기존 정보국 사례는 바뀌지 않아 도표를 유지한다.

## 대상 조사와 제작 상태

초기 조사에서 실제 계속개발 추가분은 한국 중점 **210개**, 국민정신 **123개**, 디시전 **65개**, 카테고리 **11개**, 총 **409개 콘텐츠**다. 이 수량은 파일 수·고유 그림 수·동시 활성 수가 아니다. 중점 조사에서 현행 바닐라 상속 472개와 원작 일본 중점 복원 40개를 제외했고, 정신·결정 조사에서도 이름을 바꾼 원작 복원분 13개를 별도 제외했다.

기존 AI 핵 중점 2개·선택한 정보국 표식 1개와 기존 AI 건함·방위비/승인 병무청 그림에 해당하는 8개 콘텐츠를 유지했다. CNDP 지역 디시전 13개도 유지하기로 판정했다. 실제 생성한 건설 상징 시안은 하단 지도 자리가 작아 32픽셀에서 기존 지역 윤곽과 동등한 식별성을 지키기 어려웠다. 이 시안을 무리하게 적용하거나 임의 지도로 대체하지 않았다. 이 판정에 따라 **385개 교체·24개 의도적 유지**로 통합 범위를 확정했다.

이후 실제 통합 결과는 **중점 207개·국민정신 116개·디시전 51개·카테고리 11개**, 총 **385개 콘텐츠**다. 유지 24개는 중점 3개·정신 7개·디시전 14개다. 새 생성 기반 그림은 **341종**, 출력 DDS는 **385개**, 새 일반/광택 sprite는 **592개**다. 개별 ID·원본·프롬프트·수정 이력·출력 해시·제외/유지 근거는 [현행 자산 manifest](../data/HOK_CONTINUATION_AI_ICON_REWORK_MANIFEST.json)를 따른다. 실제 강화판끼리는 같은 기반 그림과 원래 단계 표식을 공유한다.

- `focus-inventory/focus-inventory.json`: 중점 ID·sprite·텍스처·편집 입력과 원작/바닐라 제외 근거.
- `spirit-decision-inventory/inventory.json`: 정신·결정·범주별 정의·기존 공유 소비자·제외/유지 근거. 같은 그림을 빌렸다는 이유로 정책 의미·단계·색상까지 같다고 보지 않는다.
- `root-generation-records.json`, `focus-inventory/generated/`, `focus90-generation-records/`, `spirit-decision-inventory/generated-metadata/`: 실제 생성 프롬프트·도구·날짜·입력·원본·선택 파일·해시. 모델 식별자는 내장 도구에서 제공되지 않아 추정하지 않는다.
- `integration-plan.json`, `all-export-mapping.json`: 생성 완료·미완료·유지 목록과 새 연결 계획. 외부 작업용 자료이며 런타임에서 참조하지 않는다.

선택한 생성 원본은 `src/artwork/HOK_CONTINUATION/ai_icon_rework/`에 보존한다. 최종 DDS는 `gfx/interface/{goals,ideas,decisions}/HOK_KOR/ai_rework/`, 새 등록은 `interface/HOK_KOR_ai_icon_rework.gfx`를 사용한다. 실제 통합 전 경로 계획과 파일 존재·등록 확인은 구분한다. 기존 생성 원본·원작 왕관·태극·기업 로고와 과거 크레딧은 보존한다.

새 중심 삽화는 내장 `image_gen.imagegen`으로 제작하며 공개 소재 합성이나 사람이 그린 원화로 표시하지 않는다. 분야·정치색, 정책별 큰 소재, 종류별 전용 구도를 적용한다. 일반 중점 100×88, 국민정신 60×68, 결정 32×32, 범주 51×40으로 기계적 내보내기를 준비한다. 기존 실제 강화 배지는 확인된 원본 픽셀만 보존하며, 다른 정책에서 빌린 그림의 단계 표시를 새 정책의 단계로 승계하지 않는다.

## 외부 도구와 검증 구분

`pipeline/MechanicalIconExport.cs`·`export-icons.ps1`는 생성 알파 경계 정리·비율 유지 축소·선택한 기존 배지 픽셀 복사·BGRA32 DDS 변환을 담당한다. 그림을 코드로 그리거나 생성 이미지 대신 도형을 넣는 도구가 아니다. 시험용 파이프라인의 첫 배치에서 Windows PowerShell의 JSON 배열 중첩을 수정했으며 재실행 결과와 최종 자산 검증은 구분한다. 임시 시안·변환·비교표·검사 출력·백업은 모두 외부 작업 폴더에 둔다.

`integrate-icons.py`는 대상 정의의 이미지 필드와 필수 기여 주석만 국소 편집하고, 수정 전 사본을 `source-before/`에 보관한다. 변경을 역으로 적용했을 때 다른 바이트가 원본과 같은지 확인하도록 구성했다. 조립 대상은 `src/runtime/` 입력에서 수정하고 기존 조립 도구로 엔진 출력을 갱신한다. 검사 결과가 나오기 전 통과로 기록하지 않는다.

첫 20개에 이어 198개 출력의 실제 크기 비교표 `preview/first198.png`를 열람했다. 단계 표식의 초기 복사 영역이 글자 윗부분을 잘라낸 문제를 발견하고, 과거 원본 renderer의 실제 배지 좌표를 읽어 전체 I·II·III 영역으로 보정했다. 198개 재출력은 헤더·픽셀 왕복 실패 0개이며 표식이 보이는 것을 확인했다. 산업색 대신 붉은 바탕이 생성된 공작기계·양산 그림은 내장 도구로 배경 교정판을 별도 생성했다. 환제국의 해 문양 2개는 삼족오로, 민주정 내각 봉인의 다판 꽃 문양은 무문양 원판으로 교정했다. 초기 시안·수정 프롬프트·선택 이력은 구분해 보존하며 최종판은 별도 전체 검토한다. 이 표본 검토는 전체 자산·게임 화면의 검증이 아니다.

CNDP 13개 미채택 시안은 이번 작업에서 새로 만든 파일만 외부 `unselected-cndp-drafts/`로 이동했다. 이동 전후 해시는 모두 같고, 상세 대응과 원래 생성 도구 원본 위치는 `spirit-decision-inventory/cndp-draft-relocation.json`·각 생성 metadata에 남겼다. 기존 지역 디시전 DDS·sprite·지리 입력에는 손대지 않았다.

국민정신의 기존 배지는 원본 renderer에서 y=55부터 높이 12로 그려져 맨 아래 y=67 테두리에 닿는다. 이 원래 배지 픽셀은 잘라내거나 새로 그리지 않는다. 외곽 검사는 해당 보호 영역에서 원본과 같은 픽셀만 허용하고, 새 삽화가 그 밖의 캔버스 가장자리에 닿는지는 별도로 검사한다. 전체 가장자리가 반드시 투명해야 한다는 초기 검사 가정과 실제 기존 형식을 구분한다.

배지 위치를 확인한 읽기 전용 과거 소스는 `C:\hoi\test\archive-local-artifacts-20261105\original\.local-artifacts\korean-focus-icons\IconRenderer.cs`이며 SHA-256은 `5ce539624fc427fce2d0f4a553b970be1a53e159ce7550b89f5178d1071c0d16`이다. CNDP 입력은 `C:\hoi\test\hok-korean-cndp-state-development-20261108-01\artwork\sources\cndp_design.json` (`d580febf1a9da411ebaefbbf99dab23a5824b81a4d27d17e5108f858e37dbda1`)과 같은 작업의 `artwork/CndpIcons.cs`를 읽었다. 과거 renderer를 실행하거나 현재 지리의 재검증 결과로 바꾸지 않았다.

연결 소재 대조에서 숙련공 정신 한 기반 그림을 중점과 같은 선반 핸드휠·작업장갑으로 교정했다. 수문 정상화의 첫 방류형 그림은 닫힌 수문·낮은 수위·하강 표시로 교정해 범람 그림과 구분했다. 최종 207개 중점·116개 정신·51개 결정·11개 범주 전체를 실제 크기로 열람했으며 기록은 `visual-review-focus12.json`, `visual-review-focus34.json`, `visual-review-spirits.json`, `visual-review-decisions-categories.json`이다. 마지막 정상화 수정은 별도 실제 크기 PNG로 확인했다.

금융지원 첫 회색 시안은 외부 `unselected-superseded-drafts/decision_finance_allied_industry-r1.png`로 바이트 동일성을 확인해 이동했다. 이동 대응은 `finance-draft-relocation.json`·해당 생성 기록에 보존한다. 책임서명·수문 정상화의 교정 전 PNG는 실제 AI 편집 입력으로 유지한다. 공작기계·양산의 수정 전 그림은 당시 같은 선택 경로가 교정판으로 바뀌어 참조가 모호해진 점을 발견했고, 남아 있는 도구 원본을 각각 `focus_machine_workshops_input_r1.png`·`focus_mass_production_input_r1.png`로 바이트 동일하게 보존해 연결을 명확히 했다. 해당 두 SHA는 이번에 확보한 도구 파일에서 측정한 값이며 초기 기록에 없던 과거 SHA를 검증했다고 주장하지 않는다. **편집 입력 4개**의 실제 경로·해시·사용처와 이전/현재 위치 대응은 manifest의 `supporting_source_files`·각 생성 이력에 기록한다. 기존 시험 자료나 이전 세대 자산을 정리한 작업이 아니다.

## 실제 통합과 정적 확인

`integrate-icons.py --apply`는 미완료 0개·교체 385개·유지 24개일 때만 생산 파일을 편집하도록 강제한다. 실제 편집 입력 385개와 조립된 한국 중점 출력 1개의 수정 전 사본·해시는 `source-before/`·`source-backup-index.json`에 보존했다. 새 등록은 별도 GFX 한 개를 사용하며 이전 모든 sprite 이름을 유지한다. `tools/build_runtime.py --write`는 한국 중점 출력만 재조립했고 후속 `--check`는 **174출력·12,618조각·stale 0개**다.

- `pipeline/final-binding-verification.json`: **2,091통과·0실패**. 실제 디스크 입력·조립 출력에서 이미지 필드와 기여 주석 변경을 역으로 제거한 바이트가 이전과 같은지 확인했다. 각 콘텐츠 ID→이미지 필드→새 sprite→정확한 DDS와 광택의 2개 마스크/내부 overlay를 확인했다. 원래 강화 배지 89개 대상의 보호 픽셀과 실제 숫자 영역도 대조했다.
- `pipeline/integration-validation-final.json`: **2,698통과·0실패**. 최종 보존 입력 4개를 포함한 명시 1,123경로 목록으로 수정 389개·추가 734개를 대조했다. 허용 경로 밖 변경·기존 파일 제거 0개, 기존 `gfx/`·`interface/` 자산 **1,300개**와 원작 Workshop의 관련 **447개** 파일 해시 유지, 새 DDS의 형식·알파·정확한 경로·검토한 staged 사본 일치를 확인했다. 보존 입력 2개를 추가하는 중 목록 작성 완료 전에 후속 검사를 시작해 이전 허용 목록에서 그 두 파일을 보고한 중간 결과가 한 번 있었다. `pipeline/integration-validation-preallowlist.json`에 보존하며 게임 자산 결함으로 분류하지 않는다.
- 생성 PNG 복사·프롬프트·최종 해시는 현행 manifest와 각 담당의 외부 원본 검증에 보존한다. 내보내기 마지막 단일 행에서 PowerShell이 객체 하나를 직렬화한 결과는 배열로 정규화해 병합했다. 이는 helper의 JSON 처리 수정이며 이미지나 게임플레이 변경이 아니다.
- `pipeline/final-record-check.json`: **773통과·0실패**. 대상 409개·선택 기반 그림 341종·편집 입력 4개·실제 PNG 345개, 생성 기록과 입력 해시, 편집 입력 385개의 최종 바이트, 조립 중점의 일치, 유지 문서의 상대 링크 34개와 검증 기록 해시를 확인했다.

이 확인은 로드·실제 UI·효과·구저장·장기/DLC·멀티플레이 검증을 대신하지 않는다.

## 실행 환경과 설정 보존

실제 사용자 자료는 `C:\Users\jaewo\OneDrive\문서\Paradox Interactive\Hearts of Iron IV`다. 원래 선택은 RT56 사본·RT56 한국어 번역·RT56이며 작업 저장소와 다르다. 원래 설정 바이트와 기존 로그를 외부 `runtime/original-settings/`·`runtime/preexisting-logs/`에 보존한 뒤, 일반판 `mod/hearts of korea.mod`와 `mod/ugc_2743487021.mod`(Korean Language)만 사용하는 임시 검증 구성을 준비했다. 빈 `disabled_dlcs`와 실제 활성 DLC 목록은 구분한다.

교체 전 소스의 첫 전체 재시작에서 한국어 주 메뉴 `v1.20.1.0.0fd1 / 7d31 (S)`와 일반판·Korean Language 활성 로그를 관찰했다. 1936년 1월 1일 한국 새 게임이 일시정지 상태로 열렸고 초기 국민정신·산업 중점 트리를 확인한 뒤 시험 게임을 종료했다. 증거는 `runtime/baseline-ui/`와 `runtime/baseline-focus-ui-complete/`다. 이는 당시의 교체 전 관측이며 변경 후 결과와 설정 복원은 아래 후속 기록으로 구분한다. 실제 UI·효과·저장·장기/DLC/멀티플레이 검증을 합쳐 완료로 표시하지 않는다.

작업 도중 설치본과 선택 구성이 외부에서 바뀌었다. 후속 실행은 **`v1.20.2.0.25c1 (d96c)`·Steam build `27269202`**와 Anime History·HOK anime·일반판 3개 활성으로 관측됐다. 해당 화면은 `runtime/intervening-ui/`, 로그와 최신 사용자 설정·런처 pointer는 `runtime/intervening-anime-1.20.2-logs/`·`runtime/latest-settings/`·`latest-settings.json`에 별도 보존했다. 이 실행을 일반판 교체 후 검증이나 1.20.1과 동일 조건의 비교로 사용하지 않는다. 마지막 복원 대상은 최초 RT56 백업이 아니라 **이후 확인한 최신 3개 모드 구성**이다. 최초 백업·이력은 덮어쓰지 않는다.

동일 1.20.2 일반판 비교용 외부 교체 전 fixture는 `runtime/control-1.20.2-mod/`에 만들었다. `common/events/gfx/history/interface/localisation/map/music/portraits/sound`와 descriptor만 명시해 복사하고 새 `ai_rework/`·GFX는 제외했다. 이전 runtime 사본 179개를 반영한 **2,967파일·191,894,975바이트**가 모두 시작 시 baseline 해시와 같다. `runtime/control-1.20.2-fixture-manifest.json`·`control-1.20.2-fixture-filelist.txt`에 실제 목록을 보존했고 저장소·원작·설치본에는 교체 전 사본을 덮어쓰지 않았다. 비교할 때만 백업한 로컬 런처 pointer를 이 외부 사본으로 연결했다.

설치본 `countrydecisionview.gui`의 일반 결정 행 높이 41·중심 아이콘 좌표 (30,19)·문자 시작 x=63, 카테고리 아이콘 (10,16)·문자 시작 x=74를 읽어 32×32·51×40이 각각 문자 영역 앞에 들어감을 확인했다. 소스 경계 확인과 아래 실제 화면 겹침 관찰은 구분한다.

## 동일 버전 실행 결과와 복원

교체 후 저장소 일반판을 먼저 실행한 뒤 외부 교체 전 fixture를 실행했다. 둘 다 전체 프로세스를 재시작하고 **1.20.2.0.25c1·Korean Language+일반 HOK·활성 DLC 38개·민간인 난이도·역사적 AI·1936년 한국 1월 1일 정오 일시정지**에서 비교했다. 관측 체크섬은 교체 후 **`d96c (S)`**, 교체 전 **`2cb0 (S)`**다. 이미지 참조 변경 후 체크섬이 같다고 주장하지 않으며 멀티플레이 검증을 대신하지 않는다.

- 교체 후 `runtime/patched-1.20.2-ui/`: 산업 전문학교·도제교육·야간학교·생산실태조사·양산·유연생산·품질 중점의 새 삽화와 기존 원작 중점이 함께 표시됐다. 실제 잠김 상태와 I 표식을 확인했다.
- 초기 활성 `HOK_KOR_civic_established`(조직된 시민사회)·`HOK_KOR_chaebol_interfering`(재벌의 산업 간섭)의 새 그림·툴팁을 확인했다. 자원 탐사의 `HOK_KOR_expand_gangwon_coal_mines`·`HOK_KOR_expand_pohang_steelworks`는 비용 부족 비활성 상태에서 새 32×32 그림이 이름·비용 영역과 겹치지 않았다.
- 교체 전 `runtime/control-1.20.2-ui/`에서 같은 초기 정신과 산업 분기의 이전 그림이 실제로 표시돼 외부 control 사본 로드를 확인했다. 화면·해시·관측/미확인은 `runtime/ui-observations-1.20.2.json`에 보존했다.
- 각 실행의 `*-1.20.2-ui-complete/` 로그를 비교한 `runtime/comparison-1.20.2.json`은 **PASS**다. 시간 접두어를 정규화한 오류 **17행 대 17행**, 새 오류·사라진 오류 0행, 새 AI 자산 진단 0행이다. 기존 descriptor 경고와 훈장 trigger 메시지는 양쪽에 남는다. 이 결과만으로 원본 단독 원인이나 모든 HOK 경로의 무오류를 확정하지 않는다.
- 기본 게임·필수 Korean Language의 GFX 163파일에서도 새 592개 sprite 접두사 충돌은 0개다. `pipeline/external-sprite-collision-check.json`에 읽은 경로·파일 수를 기록했다.

시험 게임은 모두 종료됐고 `hoi4.exe` 잔존 0개와 Steam의 정상 초록 **플레이** 버튼을 확인했다. 외부 작업 루트의 `current-runtime-session.py` 복원 결과는 `runtime/latest-restoration.json`·`runtime/session-cleanup.json`이다. 최신 사용자 선택의 `dlc_load.json`, `settings.txt`, `mod/hearts of korea.mod` **3개 모두 백업과 바이트가 같다**. 일반판+HOK anime+Anime History 구성과 저장소를 가리키는 원래 pointer를 복원했다. 최초 RT56 백업은 이전 이력으로 보존했다.

## 확인 범위와 보존 사항

전체 원본 제작·정적 실제 크기 검토·전용 DDS/GFX 통합·이미지 필드만의 변경·기존 자산 보존·대표 UI와 동일 버전 로그·최신 설정 복원까지 위 범위에서 확인했다. 새 중점의 선택 가능/진행/완료와 실제 광택 애니메이션, 모든 새 범주의 표시·활성 결정, 정치/군종 전체 분기 화면은 확인하지 않았다. 시민 범주는 `HOK_KOR_civic_panel_unlocked`가 필요해 초기 화면에 보이지 않았으며 이를 강제로 열지 않았다. 콘솔 열기 키 한 번에 화면 변화가 없어 추가 명령·강제 효과를 실행하지 않았다. 게임을 진행하거나 저장하지 않았고, 보상 실행·구저장·1939·다른 플레이셋/번역/RT56·장기/DLC 조합·멀티플레이는 이번 이미지 검증으로 보증하지 않는다.

기존 `docs/assets/korean-fascist-mobilization-validation-20260923/`의 시험 PNG 4개·815,391바이트는 정리 미결로 유지했다. 과거 20261106 보관 경로의 부재와 실제 존재하는 20261105 경로의 내용 미대조는 [계획의 위치 기록](../HOK_CONTINUATION_AI_ICON_REWORK_PLAN.md#8-현재-자료-위치-차이와-정리-미결)을 유지한다. 이번 생성 원본·helper·검증 경로와 혼동하지 않는다.
