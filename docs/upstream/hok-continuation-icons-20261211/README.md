# 2026-12-11 계속개발 AI 아이콘 선택 입력

이 capsule은 읽기 전용 원본 `C:/hoi/hearts_of_korea`의 커밋 `7559fbe568bce3cd2f23c95df81087319e2a6c1c`에서 선택한 입력이다. 원본 작업 트리는 clean이었다. 호환판의 실제 반영·검증 경계는 [로컬 구현 기록](../../implementation/2026-12-11-continuation-ai-icons-port.md)을 따른다. 관련 이미지·연결·생성 계약을 검토·수정·재생성·검증하기 전에 이 기록과 [편집 안내](../../HOK_RUNTIME_SOURCE_LAYOUT.md)를 읽는다.

- 원본 선택 입력은 1,120개이며 기존 snapshot 식별자·내용 핀을 유지한다. [2026-12-11 외부 원화 이관](../../implementation/2026-12-11-artwork-source-relocation.md)으로 이 중 PNG345개·원본README1개를 등록한 외부 `sources/`에서 읽는다. 나머지774개는 `source/`의 원래 상대 경로에 남는다. 새 DDS385개·GFX1개와 편집 입력·manifest·계획·구현 기록은 그대로 보존한다. 원본 전체 runtime 복사본이나 기존 세 활성 source cache가 아니다.
- `before/`·`after/`는 호환판의 기존 385개 편집 입력과 영향받는 27개 조립 출력의 정확한 선조·후속 바이트다. 13개 직접 정의는 편집 입력과 runtime 출력이 같은 경로다. 새 GFX의 `after/`에는 아래의 호스트 경로 적응을 반영한다. 새 DDS는 `source/`의 동일 바이트를 후속 입력으로 재사용한다.
- [bindings.json](bindings.json)은 콘텐츠 ID별 원본/호환판 편집 경로, 출력, 이전/새 이미지 참조를 연결한다. [잠금](../../../tools/hok_continuation_icons_lock.json)이 입력·출력·과거 잠금과 원장의 정확한 바이트 계약을 소유하며 [담당 도구](../../../tools/upstream_continuation_icons.py)가 확인·반영한다.
- `ledger_before.csv`는 이번 후속 이전 원장의 고정 입력이다. 새 원장은 기존 40개 runtime 행의 후속 해시·출처와 새 자산 386행을 반영한다. 원본의 manifest 및 과거 잠금·출처 기록을 덮어쓰지 않는다.

원본 [자산 manifest](source/docs/data/HOK_CONTINUATION_AI_ICON_REWORK_MANIFEST.json)는 실제 prompt·선택 PNG·참조 입력·배지 보존·출력 해시를 기록한다. PNG와 고정README의 [현재 외부 위치·대응](../../implementation/2026-12-11-artwork-source-relocation.md)은 별도 관리하며 게임은 이를 직접 읽지 않는다. AI 생성 도구는 `image_gen.imagegen`, 실제 모델 ID는 미노출, 생성일은 2026-12-11이다. 원본 manifest의 source HEAD `9064e1b...`는 원본 작업 시작 기준이고, 이 capsule을 가져온 확정 커밋은 `7559fbe...`다. 원본의 생성·합성 기여, 기존 HOK·Paradox·외부 소재와 정확한 단계 배지의 출처를 구분한다. 이번 포트는 재생성·변환·재색칠을 수행하지 않는다.

원본 GFX의 광택 경로 `gfx/interface/goals/HOK_KOR/shine_overlay.dds` 414곳만 기존 포트의 바닐라 공용 경로 `gfx/interface/goals/shine_overlay.dds`로 적응한다. 두 실제 입력의 SHA-256은 `bb416649358c73d34aacd46bad61bc44211fac8111627b56e25f385ad98f4448`로 같았다. 원본 GFX는 `source/`에 원시 바이트 그대로 보존한다. 새 HOK payload·마스크는 로컬 DDS이며 이 광택 이미지와 `gfx/FX/buttonstate.lua`는 기록된 바닐라 호스트 공급자를 사용한다.

원본 계획·구현 기록 내부의 외부 경로와 실행 결과는 **donor의 역사 자료**다. 현재 포트에서 해당 외부 자료를 생성하거나 실행·UI·저장 검증을 재현했다는 뜻이 아니다. 이식 당시 helper·검사·기준선·미리보기는 `C:/hoi/test/hok-rt56-continuation-icons-20261211-01/`에, 후속 이관 helper·증거는 `C:/hoi/test/hok-rt56-artwork-20261211-01/helpers/`·`evidence/`에 둔다. 이관한 원화의 `sources/`와 이 capsule은 유지하는 소스·출처 입력이며 임시 시험 출력이 아니다. 공개 패키지 준비·업로드는 별도 승인 범위다.
