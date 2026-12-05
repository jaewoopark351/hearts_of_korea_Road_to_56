# 파시즘 병역·필수인력 정책 아이콘 출처

## 소집 사건의 한국 청년·입영통지서 삽화 — 2026-12-05 최종 교체

사용자가 새로 생성된 한국인 성인 청년 세 명의 통지서 사진풍 이미지를 선택하고 **“이걸로 적용해줘”**라고 승인하여 소집 사건의 공통 DDS 한 개를 교체했다. 이 절이 현재 중앙 사진의 출처다. 아래 보병 행군 사진의 해시·미가공 기록은 교체 전 이력이며 현재 중앙 사진에 적용하지 않는다.

- **생성 원본:** `image_gen.imagegen`, 2026-12-05 생성. 실제 모델 식별자는 도구에 노출되지 않아 추정하지 않았다. 참조 이미지를 전달하지 않은 새 생성물이며 실제 역사 기록사진이나 공개 이미지 팩으로 표시하지 않는다. 원본은 `C:/Users/jaewo/.codex/generated_images/01a24505-a8fa-7771-a902-b67295612b35/exec-6eb7aaa3-79db-4b01-ba64-b46596798ddc.png`다. 1374×1145 PNG·2,550,631바이트, SHA-256 `3265f8dff3017c3ac4020160ecb65f294044723e3186fa420e701258ab378e43`.
- **유지할 프로젝트 제작 원본:** [선택한 PNG](../src/artwork/HOK_KOR/mma_callup/korean_youth_enlistment_notice.png)와 [실제 생성 프롬프트](../src/artwork/HOK_KOR/mma_callup/korean_youth_enlistment_notice.prompt.txt). PNG는 생성 원본과 바이트가 같다. 생성 도구의 원본도 삭제하지 않았다. 이 두 파일은 채택한 아트의 제작 소스이며 시험 출력이 아니다.
- **유지한 테두리:** 교체 전 Paradox / HOI4 텍스처의 128바이트 DDS 헤더·전체36,960픽셀의 알파와 보호 테두리9,772픽셀 RGBA를 그대로 보존했다. 이 부분은 아래 기록의 Paradox 출처·UGC 사용 근거를 유지한다. 새 중앙 사진은 사용자 지시로 AI 생성·선택했으며 계속개발 kpopmodder의 적용 기여는 크기·포맷 변환과 통합이다. 전체를 손으로 그린 원화나 Paradox 기록사진이라고 표시하지 않는다.
- **게임용 결과:** `gfx/event_pictures/HOK_KOR/mma_callup/report_event_korean_war_march.dds`, 210×176 BGRA32·단일 프레임·mipmapCount0·147,968바이트. SHA-256 `294a9e62ac518971c6d016bc8cead8171273d3b36ba3540a24e7d3c16100efe3`. 기존 파일명과 `GFX_HOK_KOR_mma_callup_event_march`는 등록 안정성을 위해 유지한 이름이며, 새 중앙 장면이 실제 한국전쟁 사진이라는 의미가 아니다.

기존 Windows `System.Drawing`의 HighQualityBicubic으로 원본 전체를 210×176으로 줄인 뒤 기존 사진 마스크 안의 불투명 중앙27,188픽셀 RGB만 교체했다. 별도 생성·글자 재작성·대비 보정·선명화는 하지 않았고, 기존 마스크가 외곽을 가린다. 새 패키지를 설치하지 않았다. 실제 크기 PNG에서 세 얼굴과 중앙의 **입영통지서**를 확인했다.

외부 작업은 `C:/hoi/test/mma-callup-art-20261205-01/`다. `input/`은 원본 보존 사본, `before/`와 `baseline/source-before/`는 이전 DDS·등록·기록 사본, `recipe/ConvertCallup.cs`와 `convert-callup.ps1`은 변환 레시피, `preview/`는 실제 크기 검수본, `validation.json`은 형식·알파·보호영역·원본 보존과 최종 해시다. 프로젝트 PNG/프롬프트와 외부 사본·기록의 역할을 구분한다. 현재 정보는 [매니페스트의 새 revision](data/HOK_KOREAN_FASCIST_MOBILIZATION_ICON_MANIFEST.json)과 [최신 실제 UI 기록](incidents/2026-12-05-military-manpower-administration-callups.md#korean-youth-callup-art-20261205)을 따른다.

## 병무청 I·II 중앙 마크 교체 — 2026-12-05

사용자가 승인한 병무청 아이콘 작업으로 국민정신 DDS **2개만** 교체했다. 대상은 `gfx/interface/ideas/HOK_KOR/fascist_mobilization/nrsc_manpower_administration_1.dds`와 `_2.dds`다. 현재 이름은 병무청 I·II이며 기존 ID·스프라이트·상대 텍스처 경로는 유지한다. 나머지 중점 4개·국민정신 1개 그림은 보존했다. 아래 2026-09-22 본문과 접촉표는 최초 제작 이력이다.

### 채택 입력과 사용 조건

- **정부 공통 태극:** [농촌진흥청 CI 소개](https://www.rda.go.kr/board/board.do?mode=html&prgId=ogi_ciintrQuery)는 해당 저작물을 **공공누리 제1유형: 출처표시**로 개방한다. [공식 JPG/PNG ZIP](https://www.rda.go.kr/fileDownLoadDwC.do?fileNo=103)의 `png/농촌진흥청_국_상하.png`에서 공통 태극만 추출했다. 농촌진흥청 기관명은 사용하지 않았다. 공식 PNG의 청·홍색과 가로세로 비율을 유지했으며 AI로 다시 그리지 않았다. [KOGL 제1유형 약관](https://www.kogl.or.kr/info/licenseType1.do)의 출처 표시·저작인격권 존중·후원관계 오인 금지 조건을 적용한다. 읽은 CI 소개와 래스터 배포본에서는 기관 외 사용 금지 등 별도 제한을 확인하지 못했다.
- **독립 조판한 기관명:** `병무청`은 **Copyright (c) 2010, NHN Corporation / NanumGothic Bold**로 별도 조판했다. [Google Fonts 고정 커밋의 SIL Open Font License 1.1](https://github.com/google/fonts/blob/4662aa00aa3cbe69de11428b65ead922c2ab9683/ofl/nanumgothic/OFL.txt)을 확인했다. 글꼴 파일은 외부 제작 입력에만 두며 게임 모드에는 글자를 래스터화한 DDS만 포함한다. 공식 병무청 전용 글자 원화를 복제한 것이 아니다.
- **기존 테두리·배지:** 아래 Globvs / Ultimate HOI4 GFX 기여자 표시와 채택 파일의 사용 근거를 그대로 유지한다. I·II 배지는 새로 조판하지 않고 기존 DDS의 실제 픽셀을 보존했다. 계속개발 kpopmodder의 이번 기여는 허용 입력 선정, 태극 추출·크기 조정, 기관명 조판, 합성과 DDS 통합이다. 병무청·농촌진흥청 등 기관이 이 게임 모드를 후원하거나 승인했다는 의미는 없다.

[병무청 상징 페이지](https://www.mma.go.kr/contents.do?mc=usr0000248)의 공식 GIF·AI/JPG ZIP은 실물 형태 비교용으로만 외부에 보존했다. 페이지에 공공누리 표시는 확인되지 않았고, [병무청 저작권정책](https://www.mma.go.kr/minwon/contents.do?mc=usr0000284)은 미표시 자료를 “담당자와 사전에 협의한 이후에 이용”하도록 안내한다. 따라서 **병무청에서 내려받은 그래픽은 최종 합성 입력과 런타임 배포에서 제외**했다. 다른 기관의 허용 표시를 병무청 시그니처 전체에 대한 허락으로 확대하지 않는다. 채택 결과는 허용된 정부 공통 태극과 자체 기관명 조판의 조합이다.

### 제작·보존·검수 위치

작업 폴더는 `C:/hoi/test/mma-callup-20261205-01/agent-assets/`다. `asset-source-provenance.json`에 공식 URL·다운로드/ZIP 내부 경로·입력·권한 원문 사본·해시·제외 자료를, `recipe/`에 기존 `IconRenderer.cs`의 읽기 전용 원본 사본과 이번 네이티브 C#/PowerShell 합성 레시피를 기록했다. `before/`에는 두 기존 DDS와 변경 전 크레딧·매니페스트가 있다. `staged/`의 DDS와 `preview/`의 실제 크기 PNG는 검수본이며 런타임은 위 프로젝트 경로만 사용한다. 불완전하게 내려받은 정부 AI ZIP은 제작 입력에서 제외하고 완전한 공식 투명 PNG를 사용했다.

과거 프레임·renderer 입력은 이 환경에서 실제 존재하는 `C:/hoi/test/archive-local-artifacts-20261105/original/.local-artifacts/`에서 읽어 필요한 파일만 새 외부 폴더에 복사했다. [보관 안내](HOK_DEVELOPMENT_ARTIFACT_ARCHIVE.md)의 20261106 경로는 이번 환경에 없어 현재 실제 읽은 출처와 구분한다. 보관본과 과거 기록은 수정하지 않았다.

정적 검수 `icon-static-validation.json`은 두 DDS의 **60×68 / BGRA32 / 단일 프레임 / 기존 128바이트 헤더 동일**, 중앙 소재 상자 `x6..53, y10..51` 밖 RGBA 변경 **0픽셀**, I·II 사이의 기존 배지 밖 동일, 기존 sprite→프로젝트 상대 파일 연결을 확인했다. 기본 차콜·갈색 원판의 테두리와 단계 배지는 유지하고 흰 삽입면·태극·기관명만 중앙에 합성했다. 실제 크기 PNG를 열어 태극·명칭·단계를 확인했다. 최신 파일 해시는 [매니페스트](data/HOK_KOREAN_FASCIST_MOBILIZATION_ICON_MANIFEST.json)의 `revision_20261205`와 각 `ideas` 항목을 따른다.

이 이미지 담당 작업에서는 게임을 실행하지 않았다. 새 그림의 게임 표시 결과는 후속 구현 사건 기록에서 별도로 판정한다. 기존 idea→sprite→texture 관계는 변하지 않아 표시 자산 구조 도표를 유지했다. 기존 `docs/assets/korean-fascist-mobilization-validation-20260923/`의 시험 PNG 4개(815,391바이트)는 정리 미결 자료로 유지하며 이번에 이동·삭제하지 않았다.

## 소집 사건의 보병 행군 삽화 — 2026-12-05 선행 이력

실제 소집 사건 화면에서 기존 재사용 `fighters` 그림이 전투기 비행장 장면으로 확인되어, 보병의 소집·입영이라는 주제에 맞는 **바닐라 삽화 1개**를 추가했다. 설치본 `gfx/event_pictures/report_event_korean_war_march.dds`를 직접 PNG로 열어 소총·배낭을 멘 보병들의 행군 장면을 확인했다. 다른 두 후보도 열어 비교했다. 파일명의 한국전쟁 표기를 자료 출처로 보존하며 사진의 정확한 촬영일·부대나 1936년 병무청의 실물 장면이라고 주장하지 않는다.

- 원본: **Paradox Interactive / Hearts of Iron IV Operation Postern v1.20.1.0.0fd1**, `C:/Program Files (x86)/Steam/steamapps/common/Hearts of Iron IV/gfx/event_pictures/report_event_korean_war_march.dds`. 개별 기록사진 작가는 제공 텍스처 자료에서 확인되지 않았다. [Paradox User Agreement §5](https://legal.paradoxplaza.com/eula?locale=en)의 비상업적 게임 UGC 허용 범위에서 동일 HOI4 모드용으로 재사용하며 원본 게임·제3자 권리는 유지한다. 독립 공개 이미지 라이선스나 KOGL·CC 허가로 표시하지 않는다.
- 프로젝트 사본: `gfx/event_pictures/HOK_KOR/mma_callup/report_event_korean_war_march.dds`. **원본 바이트 그대로** 복사해 210×176 BGRA32·알파·투명 사진 테두리·단일 프레임·mipmapCount0를 보존했다. 자르기·확대축소·재색칠·DDS 재인코딩·AI 생성은 하지 않았다. SHA-256은 `61d915e8aa0f55b1bf7196aae368a4f7d9aad4c017608e3b4c10df20247e7ee5`다.
- 전용 참조: `interface/HOK_KOR_mma_callup_event_pictures.gfx`의 `GFX_HOK_KOR_mma_callup_event_march`. 이 GFX는 조립 출력이 아닌 직접 유지 등록 파일이며 프로젝트 내부 상대 텍스처 경로만 사용한다. 보이는 사건 `HOK_KOR_MMA.1`~`.5`가 사용할 ID다. 사건의 실제 picture 교체는 본체 구현 담당 범위이며 이 이미지 하위작업에서 사건 로직은 수정하지 않았다. 숨은 `.11`~`.15`에 그림을 붙이지 않는다.

외부 검수 위치는 `C:/hoi/test/mma-callup-20261205-01/agent-assets/event-picture/`다. `preview/`에 실제 열어 본 후보 PNG, `validation.json`에 원본·사본 해시/형식·스프라이트 유일성·출처·이용조건 사본과 실제 호출 참조 수를 기록했다. 기존 두 병무청 정신 아이콘, 다른 5개 F3 그림, civic `fighters` DDS/GFX는 유지한다. 그림 담당자는 게임을 실행하지 않았으며 실제 새 사건 삽화 표시는 전체 재시작 후 별도 UI 관측으로 기록한다. 기존 event→sprite→로컬 texture라는 구조 관계는 같아 대표 도표는 유지했다.

## 2026-09-22 최초 제작 기록

2026-09-22. F3 중점 4개, 병역행정 체계 I·II와 필수인력 배치정책 국민정신 3개를 위한 신규 DDS 7개다. 기준은 `feat/korean-focus-expansion-ai` / `691ffa37740237feddf0b44fc68cfa47b10d76bf` 위의 미커밋 F1 군수조달·F2 참모업무·정치 압축 구현 상태다. 기존 이미지·GFX·매니페스트는 보존했다. 결정·범주 그림은 이번 범위에 없다.

제작 방법은 **허용된 로컬 PNG 부품 재사용·새 합성과 직접 그린 헬멧·군번표·소집 달력 도형**이다. AI 생성·새 다운로드·도구 설치는 하지 않았다. ID·스프라이트, 부품별 원본·최종 해시, 합성 좌표와 도형 소스는 [전용 매니페스트](data/HOK_KOREAN_FASCIST_MOBILIZATION_ICON_MANIFEST.json)에 기록한다.

## 원본과 재사용 근거

[Globvs / Ultimate HOI4 GFX](https://github.com/Globvs/Ultimate-HOI4-GFX)의 고정 커밋 `3626dc83c8573d6603fa497138090b04b64a15ba`에서 이미 프로젝트 내부 `.local-artifacts/korean-focus-icons/sources/Ultimate-HOI4-GFX/`에 보존한 PNG 5개를 사용했다. 모든 원본을 기존 source-manifest의 SHA-256과 렌더링 전에 대조했다.

[고정 커밋 CREDITS.txt](https://github.com/Globvs/Ultimate-HOI4-GFX/blob/3626dc83c8573d6603fa497138090b04b64a15ba/CREDITS.txt)는 기여자 동의와 자유로운 사용을 명시한다. [원문 보존본](assets/korean-focus-icons/UPSTREAM_CREDITS.txt)의 SHA-256은 `cf220dc66463d75163f7690ad77b02b662d0c05ca5d53dc62d33ed504512a7f5`다. 이 근거는 채택한 팩 파일에 한정한다. 기여자가 참여한 다른 모드·작품 전체의 허가나 별도 MIT·CC 라이선스를 추정하지 않는다.

원 기여 표시는 **Globvs / Ultimate HOI4 GFX contributors**다. 파일별 작가 대응 자료가 없어 각 파일의 개별 원저자는 미상이다. 보존된 전체 명단은 Globvs, HOI4 GFX Modding Database, ThePinkPanzer, Gunnar von Pontius, Pacifica, That Guy Called Curly, Deathlinger, Edouard_Saladier, scarecroww, joshyflip, Indycyclone77, grestin, AtomicSoviet이다. 모두를 각 이미지의 공동 제작자라고 단정하지 않으며, CREDITS의 The New Order 언급을 그 모드의 다른 그림에 대한 허가로 확대하지 않는다.

배경 원본은 `Focus Backgrounds/Circle with Ribbon2.png`와 `National Spirit Backgrounds/Circle.png`다. 중앙 부품은 `Focus & National Spirits Pieces/`의 `Paper.png`, `Factories2.png`, `Worker.png`다. 실제 원본과 기존 접촉표를 열어 명부·공장·모자 쓴 전신 노동자의 모습을 확인했다. 노동자 원본의 가로세로 비율과 색을 유지했다.

## 정책별 구성

| 대상 | 소재와 의미 |
|---|---|
| 병역행정 명부 | 명부와 직접 그린 금속 군번표·연결 고리 |
| 예비인력 소집계획 | 직접 그린 일반적인 예비군 헬멧과 소집 날짜를 표시한 달력 |
| 필수인력 배치기준 | 숙련노동자·공장·인사명부 |
| 병역행정 일원화 | 통합 명부와 군·공장을 나타내는 헬멧·공장 |
| 병역행정 체계 I·II | 일원화 중점과 같은 명부·헬멧·공장 소재, 실제 강화 단계 배지 |
| 필수인력 배치정책 | 배치기준 중점과 같은 노동자·공장·명부 소재. 단일 정신이므로 단계 배지 없음 |

계속개발 **kpopmodder**의 기여는 의미별 부품 선정, 크기별 레이어 합성, 배경색 가공, 새 헬멧·군번표·달력 도형, DDS 변환과 통합이다. 팩 부품의 원화를 후속 팀의 새 창작으로 표시하지 않는다. 새 헬멧과 군번표는 특정 실물·군복 체계의 정확한 복원을 주장하지 않는 일반적인 병역행정 상징이다. 새 도형은 `ManpowerMarks.cs`에 곡선·금속 명암·테두리·표식 좌표로 기록했다.

기존 `IconRenderer.cs`와 `BackgroundColors.cs`는 변경하지 않았다. F3 전용 `build-icons.ps1`, `ManpowerMarks.cs`, 입력 명세, 중간 PNG·마스크·검수 결과는 `.local-artifacts/korean-fascist-mobilization-icons/`에 보존했다. F1·F2의 기존 제작 스크립트를 재실행하거나 수정하지 않았다.

## 색상·형식·참조

F1·F2와 같은 정치 가지의 **차콜·갈색 RGB(70,60,48)**을 원판 배경에만 적용했다. 배경 명암·알파와 금속 테두리·월계를 유지하고 중앙 원본 부품에는 색 필터를 적용하지 않는다. 새 헬멧·군번표·달력은 이 금속색 계열에 맞춰 직접 그렸다. 분야 소재가 군·산업이어도 파시즘 정치 가지에 속하므로 배경색은 이 계열에 고정된다. 현재 집권 이념에 따라 바뀌지 않는다.

- 중점: `gfx/interface/goals/HOK_KOR/fascist_mobilization/`의 100×88 DDS 4개.
- 국민정신: `gfx/interface/ideas/HOK_KOR/fascist_mobilization/`의 60×68 DDS 3개. 병역행정 체계에만 실제 I·II 강화를 표시한다.
- `interface/HOK_KOR_fascist_mobilization_icons.gfx`의 일반 7개와 `_shine.gfx`의 광택 4개 스프라이트는 모두 프로젝트 내부 상대 경로를 사용한다.

모든 출력은 알파를 포함한 BGRA32 DDS 단일 프레임이다. 동종 프로젝트 DDS의 128바이트 헤더를 그대로 사용했다. 중점은 mipmapCount 1과 행 피치, 정신은 mipmapCount 0과 전체 선형 크기를 유지하며 실제 페이로드는 기본 해상도 한 장이다. 추가 축소 밉맵 레벨은 없다. 정신은 중점을 통째로 축소하지 않고 소재 배치를 별도로 구성했다.

광택은 기존 내부 파일 `gfx/interface/goals/HOK_KOR/shine_overlay.dds`를 공유한다. 원본은 **Paradox Interactive / HOI4 1.19.3**의 `gfx/interface/goals/shine_overlay.dds`이며 SHA-256은 `bb416649358c73d34aacd46bad61bc44211fac8111627b56e25f385ad98f4448`이다. 이번에 복사·수정하지 않았다. 공개 팩의 CREDITS와 별개인 바닐라 모드용 재사용 자산으로 기록한다.

## 검수 범위

[실제 크기 접촉표](assets/korean-fascist-mobilization-icons/contact-sheet.png)는 7개 출력 DDS를 확대 없이 보여 준다. 명부·군번표, 헬멧·달력, 노동자·공장, 통합 명부의 차이와 어두운 원판의 금속 테두리 대비를 확인했다. 병역행정 I·II는 배지 밖 픽셀이 동일하며 필수인력 정신에는 배지가 없다. 접촉표는 게임 화면이 아니다.

DDS 형식·헤더·크기·알파·해시, 스프라이트 중복과 내부 참조·대소문자, 광택 오버레이, 원본·제작 소스 해시, 배경 마스크 밖 픽셀과 알파 보존, I·II의 배지 밖 불변, 기존 runtime DDS 불변을 점검했다. 결과는 `.local-artifacts/korean-fascist-mobilization-icons/validation.json`을 따른다. 이미지 담당자는 게임을 실행하지 않았다. 잠김·진행·완료·광택·정신 교체의 실제 표시는 별도 런타임 검증 대상이다.
