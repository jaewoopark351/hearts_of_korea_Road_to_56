# 병무청 아이콘·소집 사건 그림의 호환판 선택

## 2026-12-05 후속 — 한국 청년과 입영통지서가 현재 중앙 사진

사용자가 갱신한 원본 그림을 호환판에 반영하도록 승인한 후속 작업이다. 현재 사건 그림의 중앙은 **한국인 성인 청년 세 명이 입영통지서를 든 AI 생성 사진풍 장면**이다. 아래 최초 이식의 바닐라 보병 행군 사진과 `61d915...` 해시는 선행 이력이며 현재 중앙 장면의 출처가 아니다. 병무청 I·II 아이콘은 이번 후속에서 바꾸지 않는다.

새 DDS의 SHA-256은 `294a9e62ac518971c6d016bc8cead8171273d3b36ba3540a24e7d3c16100efe3`, GFX의 SHA-256은 `1b1291a64b474a782807b16ad93c6b443e480a68820f62a8a68e7c5b51f99c14`다. 게임 경로·sprite·표시 사건 다섯 개는 아래 표와 같다. 기존 `report_event_korean_war_march` 파일명은 안정된 등록 이름이며 새 중앙 장면이 한국전쟁 기록사진이라는 뜻이 아니다. 호환판은 원본의 선택한 DDS/GFX 바이트를 복사하며 새 이미지를 생성하거나 제작 변환을 재실행하지 않는다. GFX 변경은 이 출처를 밝히는 기여 주석뿐이다.

| 제작 소스·역할 | 원본과 유지 사본 |
|---|---|
| 실제 선택한 PNG | 원본 HOK `src/artwork/HOK_KOR/mma_callup/korean_youth_enlistment_notice.png` → [호환판 유지 사본](sources/korean_youth_enlistment_notice.png). 1374×1145·2,550,631바이트·SHA-256 `3265f8dff3017c3ac4020160ecb65f294044723e3186fa420e701258ab378e43`. 생성 도구 원본 및 donor master와 같은 바이트다. |
| 실제 생성 프롬프트 | 원본 HOK의 같은 이름 `.prompt.txt` → [원문 유지 사본](sources/korean_youth_enlistment_notice.prompt.txt). SHA-256 `e036b18785bef10f9a1b1fdcece4def622df36749d84f48921b32262ac2c3b88`. 재구성한 프롬프트가 아니다. |
| 생성 출처 | `image_gen.imagegen`, 2026-12-05. 실제 모델 식별자는 노출되지 않았고 참조 이미지가 없는 생성물이다. 생성 원본 경로는 `C:/Users/jaewo/.codex/generated_images/01a24505-a8fa-7771-a902-b67295612b35/exec-6eb7aaa3-79db-4b01-ba64-b46596798ddc.png`. 실제 역사 사진·공개 이미지 팩·손으로 그린 원화로 표시하지 않는다. |
| 원본 후처리 레시피 | `C:/hoi/test/mma-callup-art-20261205-01/recipe/`의 [ConvertCallup.cs](recipes/ConvertCallup.cs)·[convert-callup.ps1](recipes/convert-callup.ps1)를 원문 보존한다. 역사적 절대 경로를 가진 비활성 제작 자료이며 호환판에서 실행하지 않았다. |

원본의 후처리는 전체 PNG를 Windows `System.Drawing` HighQualityBicubic으로 210×176에 맞춘 뒤 기존 불투명 내부 27,188픽셀의 RGB만 교체했다. 기존 DDS 헤더 128바이트, 전체 36,960픽셀의 alpha와 보호 테두리 9,772픽셀 RGBA는 유지한다. 이 **상속 프레임·헤더·alpha**는 아래 Paradox / HOI4 출처·UGC 사용 근거를 유지하고, 새로운 중앙 장면은 사용자가 요청·선택한 AI 생성물로 별도 표시한다. kpopmodder의 원본 적용 기여는 크기·포맷 변환과 통합, 호환판 기여는 선택 이식·출처 보존·정적 확인이다.

[현재 자산 manifest](../../data/HOK_RT56_MMA_CALLUP_ASSET_MANIFEST.json)의 `photo_revision_20261205_korean_notice`와 [새 donor 선택 기록](donor-selected-korean-notice-record.json)에 원본·사본 역할·고정 해시·방법·모델 미노출·참조 이미지 없음이 있다. 기존 [선행 donor 기록](donor-selected-artwork-record.json)과 허용 근거 사본은 덮어쓰지 않았다. 이전 `61d915...` DDS/GFX 정보는 manifest의 `history_event_picture_vanilla_march_20261205`에 보존하며 과거 검사를 새 그림의 검사로 바꾸지 않는다.

이번 소스 확인은 donor DDS·GFX 해시, 210×176 BGRA32·147,968바이트·단일 프레임, 기존 헤더·전체 alpha 동일, 보호 RGBA 변경 0, PNG/실제 프롬프트 해시와 생성 원본 바이트 일치를 직접 대조했다. 현재 donor DDS를 외부 PNG로 디코딩해 실제 크기에서 세 얼굴과 중앙 `입영통지서`를 확인했다. 새 증거 경로는 `C:/hoi/test/hok-rt56-mma-photo-update-20261205-01/artwork/`이며 기존 미리보기·검사는 선행 작업의 결과로 보존한다. 이 아트 하위작업은 게임을 실행하지 않았고 donor의 실제 UI 성공은 호환판 UI 성공이 아니다. 호환판 반영·실제 검증 상태는 [새 후속 구현 기록](../../implementation/2026-12-05-mma-callup-photo-update-port.md)을 따른다.

사건 → 기존 프로젝트 sprite → 같은 로컬 texture의 관계가 같아 표시 구조 도표를 유지한다. 게임플레이·현지화·기관 아이콘과 기존 유지 소스는 변경하지 않는다. 이 PNG/프롬프트와 레시피는 채택한 아트의 유지 제작 원본이며 시험 출력과 구분한다. 공개 패키지는 별도 런타임 allowlist와 공개 크레딧 검토를 따른다.

## 2026-12-05 최초 이식 기록 — 보병 행군 중앙 사진은 선행 이력

2026-12-05, Asia/Seoul. 원본 HOK `c67b3f58ce03fd8a2b40b6a279efdb9fa568f71c` 위 미커밋 업데이트의 **국민정신 DDS 2개·사건 DDS 1개·전용 GFX 1개**를 같은 바이트로 선택 이식했다. 원본과 호환판 저작·그림 출처를 구분하고, 기존 ID·스프라이트·프레임·단계 배지·파시즘 배경색을 유지한다. 이번 호환판 작업은 생성·재색칠·DDS 재인코딩이나 원본 제작 레시피 실행을 하지 않았다.

이 자산을 수정·재생성·검증하기 전에 [자산 manifest](../../data/HOK_RT56_MMA_CALLUP_ASSET_MANIFEST.json), [원본의 선택 제작 기록](donor-selected-artwork-record.json), [개발 자료 안내](../../HOK_DEVELOPMENT_ARTIFACT_ARCHIVE.md)를 읽는다. 역사 기록의 절대 경로와 실행 결과를 현재 편집 원본이나 호환판 검증 결과로 사용하지 않는다.

| 한국 콘텐츠 | 호환판 연결·선택 결과 |
|---|---|
| 병무청 I·II | `HOK_KOR_nrsc_manpower_administration_1/2` → 기존 `GFX_idea_HOK_KOR_icon_nrsc_manpower_administration_1/2` → `gfx/interface/ideas/HOK_KOR/fascist_mobilization/nrsc_manpower_administration_1/2.dds`. 기존 GFX는 유지한다. 60×68 BGRA32·alpha·단일 프레임이며 중앙 소재만 변경했다. |
| 표시 사건 1–5 | `HOK_KOR_MMA.1`–`.5` → `GFX_HOK_KOR_mma_callup_event_march` → `gfx/event_pictures/HOK_KOR/mma_callup/report_event_korean_war_march.dds`. 새 전용 GFX는 프로젝트 상대경로를 사용한다. 210×176 BGRA32·alpha·단일 프레임이다. 숨은 사건에는 그림을 추가하지 않는다. |

병무청 아이콘은 원본 kpopmodder가 허용된 정부 공통 태극과 독립 조판한 기관명을 기존 프레임에 합성한 결과다. AI 생성물이 아니다. [농촌진흥청 CI 소개](https://www.rda.go.kr/board/board.do?mode=html&prgId=ogi_ciintrQuery)의 공식 배포 PNG에서 **정부 공통 태극만** 채택하고 농촌진흥청 글자는 제외했다. 원본의 [공공누리 제1유형 약관](https://www.kogl.or.kr/info/licenseType1.do) 근거와 출처표시·저작인격권 존중·후원관계 오인 금지 조건을 보존한다. 병무청의 허가 미확인 전용 시그니처 원화는 채택·배포하지 않는다. 어느 기관도 이 모드를 후원하거나 승인했다는 뜻이 아니다.

`병무청` 글자는 **Copyright (c) 2010, NHN Corporation / NanumGothic Bold**로 별도 조판했다. [고정 Google Fonts 커밋](https://github.com/google/fonts/tree/4662aa00aa3cbe69de11428b65ead922c2ab9683/ofl/nanumgothic)의 [SIL Open Font License 1.1 원문](licences/NanumGothic-OFL.txt)을 font 개발 원본과 함께 보존한다. 폰트는 `sources/`의 재현용 입력이며 런타임 파일이나 공개 패키지에 자동 포함할 대상이 아니다.

기존 테두리·월계·배지는 **Globvs / Ultimate HOI4 GFX contributors**의 허용 부품과 원본 HOK의 이전 합성 결과다. 고정 팩 커밋 `3626dc83c8573d6603fa497138090b04b64a15ba`의 기여자 동의·자유 사용 문구와 [기존 전체 크레딧](../korean-focus-icons/UPSTREAM_CREDITS.txt)을 유지한다. 개별 이미지 작가가 확인되지 않은 부품을 특정 작가의 그림으로 단정하지 않으며 다른 참여 모드 전체의 허가로 확대하지 않는다. 원본 기여는 소재 선정·태극 추출·글자 조판·합성·통합이고, 이번 호환판 기여는 선택 이식과 출처·정적 확인이다.

행군 그림은 **Paradox Interactive / Hearts of Iron IV Operation Postern v1.20.1.0.0fd1**의 `gfx/event_pictures/report_event_korean_war_march.dds`와 동일하다. 원본 HOK가 [Paradox User Agreement §5](https://legal.paradoxplaza.com/eula?locale=en)의 비상업적 HOI4 UGC 근거로 채택한 파일이다. 게임·제3자 권리를 유지하며 공개 이미지 라이선스·KOGL·CC·AI 생성으로 표시하지 않는다. 제공 텍스처에서 개별 기록사진 작가는 확인되지 않았다. 사진은 소총·배낭을 멘 보병 행군을 보여 주며 1936년 병무청·특정 부대의 실제 장면이라고 주장하지 않는다. 설치 바닐라·donor·호환판의 SHA-256은 모두 `61d915e8aa0f55b1bf7196aae368a4f7d9aad4c017608e3b4c10df20247e7ee5`다.

`sources/`는 선택 PNG·폰트와 프레임/배지 입력 DDS, `licences/`와 `permissions/`는 원본 저작권·허용 근거의 사본이다. 원본 위치·사본 역할·크기·해시는 manifest의 `retained_inputs`에서 추적한다. `recipes/`는 원본 제작 소스의 바이트 보존본이며 **역사적 절대 경로를 가진 비활성 자료**다. 실행하려면 현재 경로·출력 위치를 먼저 검토해야 한다. 공식 병무청 그래픽 후보·미리보기·진단·시험 보고서는 이 자료에 포함하지 않는다.

이번 정적 검사는 두 60×68 DDS의 128바이트 헤더 유지, 중앙 상자 `x6..53, y10..51` 밖 RGBA 변경 0픽셀, stage 배지 보존, 행군 DDS의 설치본 바이트 일치와 상대경로 연결을 확인했다. 현재 DDS를 외부 PNG로 디코딩해 실제 크기로도 확인했다. 검사·미리보기는 `C:/hoi/test/hok-rt56-ideological-update-20261205-01/localisation-artwork/`에 두며 저장소 개발 자료와 구분한다. **호환판 게임 화면·효과·저장 검증은 수행하지 않았고 원본의 실행 결과를 합산하지 않는다.**

idea/event → 프로젝트 sprite → 로컬 texture라는 관계와 기존 파시즘 배경색·프레임은 같아 표시 구조 도표·기존 색상 계획을 유지한다. 레거시 그림과 civic 비행장 그림·다른 호출자는 변경하지 않는다. 공개 패키지를 별도로 준비할 때 개발 폰트·레시피·권한 캡처는 런타임 allowlist에서 제외하고 필요한 공개 크레딧·허용 고지는 명시적으로 선택한다.
