# 2026-12-11 외부 원화 PNG의 로컬 Git 이력 제거

**별도 후속 커밋·푸시 승인:** 사용자가 이후 원화 외부화·지침·잠금·이력 기록17개 경로의 영문 커밋과 원격 반영을 명시적으로 요청했다. 원격 `refs/heads/feat/korean-focus-update-20260922`의 tip이6426a0a2임을 읽기 확인했고, 해당 값에 한정한 `--force-with-lease`로 재작성 이력과 후속 커밋만 반영한다. 아래의 「미커밋·원격 미반영」은 앞선 로컬 정리 완료 당시 상태다. 후속 실제 commit/remote SHA·결과는 `C:/hoi/test/hok-rt56-external-artwork-publish-20261211-01/commit-push-result.json`에 별도로 기록하며 승인·계획을 실행 성공으로 대신하지 않는다.720eaf2a는 필터링된 기존 아이콘 커밋이고, 원화 이관 후속 커밋의 부모가 된다. 다른 브랜치·태그·Workshop은 반영 대상이 아니다.

상태: **로컬 이력·객체 저장소 정리 완료 / 게임 파일·미커밋 변경 보존 / 원격 미반영**. 현재 로컬 커밋 ID, 이전 ID 조회, 백업 복원, 다른 PC 동기화 또는 후속 푸시를 검토하기 전에 이 기록과 [원화 외부 이관 기록](2026-12-11-artwork-source-relocation.md)을 읽는다. 원화 보관·재현에는 [보관 스킬](../skills/hok-rt56-artwork-source-storage/SKILL.md)을 계속 적용한다.

## 승인 범위와 커밋 매핑

사용자의 「과거 이력에서 PNG 제거」 요청으로 앞서 외부로 옮긴 원화·보조 PNG345개만 로컬 Git 이력에서 제거했다. 일반 PNG 전체, 게임용 DDS/GFX, 지도·음악·코드·문서 그림은 제거하지 않았다. 원본 HOK·RT56·게임 설치·사용자 데이터는 수정하지 않았다. 이번 요청은 원격 강제 푸시 또는 앞선 미커밋 원화 이관 변경의 새 커밋으로 확대하지 않았다.

| 항목 | 이전 → 현재 |
|---|---|
| 로컬 브랜치 | `feat/korean-focus-update-20260922` 유지 |
| 마지막 커밋 | `6426a0a202e8bcc855dbe73a5d46376e1869b74d` → `720eaf2aeeb6b96b31e77b2c4be506709efee04e` |
| 부모·이전 이력 | `6c2bbe29e08ef9038089f0ac0a556afd8733abe3`와 모든 이전 commit ID 유지 |
| 메시지·작성 정보 | `Port updated HOK continuation AI icons`의 원문 메시지·작성자·커미터·날짜·부모를 그대로 유지하고 tree 줄만 변경 |
| 대상 경로 | `docs/upstream/hok-continuation-icons-20261211/source/src/artwork/HOK_CONTINUATION/ai_icon_rework/` 아래345개 `.png` |
| 대상 blob | 서로 다른345개, 원시 내용 합계833,905,569바이트. 같은 폴더의 README는 이력에 유지 |
| 실제 원화 | `C:/hoi/test/hok-rt56-artwork-20261211-01/sources/src/artwork/HOK_CONTINUATION/ai_icon_rework/`의345PNG+README346파일·833,907,297바이트 그대로 |

원래6426의 ID는 이전 이식·이관 당시의 출처·기준선이다. 그 기록과 source pin을 새 ID로 일괄 바꾸지 않고 위 매핑으로 해석한다. 이력에서 원화를 뺀 과거 커밋의 깨끗한 checkout은 당시의 저장소 내부 PNG를 제공하지 않는다. **현재 미커밋 이관 코드·지침이 외부 원화 resolver를 제공**하며 그대로 보존했다. 해당 변경을 자동 커밋하거나 과거 clean-checkout의 개발 검사 통과를 주장하지 않는다. 완성 게임용 파일의 동일성은 별도로 확인했다.

## 백업·객체 저장소

| 위치·역할 | 실제 기록 |
|---|---|
| 작업 root | `C:/hoi/test/hok-rt56-png-history-20261211-01/` |
| 원래 `.git` 전체 | 외부 `backup/git/`,80파일·988,527,647바이트, 원본/사본 파일별 SHA-256 일치 |
| 기존 미커밋15파일 | 외부 `backup/worktree/`,10,896,064바이트. refs/index 조정 직후·격리/문서 보완 전에 복사했고 최초 작업 파일 해시와 전부 일치 |
| 원래 객체 파일 | 외부 `quarantine/objects/`,43파일·985,239,352바이트. 새 저장소 검증 뒤 native PowerShell로 이동·사후 해시 대조 |
| 새 객체 저장소 | `.git/objects/pack/pack-e4f373b6f63bc32dcf48eb38974c0ccfb35cf234.*`,pack/idx/rev3개·157,168,038바이트 |
| 유지할 매핑·목록 | 외부 `evidence/baseline.json`, `git-backup-manifest.json`, `targets.json`, `candidate-result.json`, `candidate-manifest.json` |

전체 `gc --prune=now`를 실행하지 않았다. 기존 refs/reflog에서 도달하지 않는18,044개 객체·약67MB도 조사해 보존했다. 원래 객체 중 PNG345개와 그 PNG를 참조하는 tree9개·commit1개만 제외하고, 나머지35,027개는 같은 ID·타입·크기로 새 pack에 모두 유지했다. 필터링한 tree9개·commit1개를 더한 최종 객체 수는35,037개다. 따라서 이 작업을 「기존 dangling 자료 전체 삭제」로 해석하지 않는다.

임시 후보와 보관 Git은 외부에서 만들었으며 제작 도구를 새로 설치하지 않았다. 첫 외부 후보의 alternates 경로 줄끝 문제는 실제 저장소를 수정하기 전에 발견해 LF로 고쳤고 첫 후보·helper는 외부에 남겼다. 최종 실제 저장소에는 alternates가 없으며 원화 blob을 외부 Git에서 자동으로 빌려 읽지 않는다.

## refs·index·reflog 처리와 원격 경계

로컬 브랜치는 기존 ID를 확인하는 CAS transaction으로 새 ID에 연결했다. 이전 PNG를 계속 붙잡는 **로컬** `refs/remotes/origin/feat/korean-focus-update-20260922` 추적 ref만 제거했다. 실제 원격 브랜치를 삭제하거나 변경한 것이 아니다. `origin` URL·fetch 설정·브랜치 upstream 설정, origin/main과 origin/HEAD, Codex tree ref6개는 유지했다. `ORIG_HEAD`·`FETCH_HEAD`도 원본과 같다.

실제 index에서는 대상 PNG345개 항목만 제거해 새 HEAD와 맞췄다. 다른 mode/blob/경로는 그대로다. reflog의 old/new SHA 필드에서 이전6426을 새 ID로 매핑하고 나머지 줄·기록 내용을 보존했다. 현재 이력과 무관한 reflog를 전체 만료시키지 않았다.

현재 upstream은 로컬 추적 ref 부재로 gone으로 표시될 수 있다. **원격은 이번에 변경하지 않았으며**, 후속 원격 반영에는 당시 원격 tip 재확인과 별도 강제 푸시 승인이 필요하다. 그 전에 fetch로 원격의 기존 이력을 다시 받으면 PNG 객체가 로컬에 재유입될 수 있다. 다른 PC·클론도 별도 동기화가 필요하다. 이 기록은 자동 푸시·복원·재동기화 실행 지시가 아니다.

## 실제 확인

| 확인 | 결과·외부 증거 |
|---|---|
| 독립 후보 | `independent-candidate-review.json`:375 PASS /0 FAIL. 모든 객체 집합·tree 내용·mode·commit 원문·refs/symrefs·345개 HEAD 경로 삭제·기존 중요 ID와 standalone strict fsck 확인 |
| 미커밋·게임 파일 | `independent-worktree-guard.json`:50 PASS /0 FAIL. 이력 문서 추가 전18,226파일·406,057,672바이트가 전부 작업 전과 동일. 외부 원화346개도 원래 SHA-256과 일치 |
| 실제 저장소 사후 | `independent-postquarantine-git-guard.json`:51 PASS /0 FAIL. 실제 로컬 Git에서345개 PNG blob missing, index의 PNG 외 항목·기존 중요 commit4개·material source38개·원장/descriptor blob 조회 보존 |
| 객체 정합성 | `production-object-store-review.json`·`production-fsck.log`:실제 `.git`의35,037개 객체가 검증된 후보 집합과 정확히 일치. `git fsck --full --strict` 통과, 대상 blob·옛 tree/commit355개 부재·reflog SHA 필드 정합성 확인 |
| 게임·전체 static | Git metadata 작업이므로 게임·전체 gameplay validator를 재실행하지 않았다. 앞선 원화 이관의26 PASS/88 ERROR는 당시 결과이며 새 실행으로 합산하지 않음 |

PNG pending deletion345개는 새 이력 자체에서 사라져, 문서 보완 전 미커밋 상태는 기존 수정13개·README 삭제1개·신규2개로 보존됐다. 이 기록과 현재 안내 링크만 뒤에 추가했다. 기존 원화 이관/AGENTS/SKILL 변경을 새 커밋으로 만들지 않았다. 외부 source cache·원화·기존 Python cache21개도 그대로며 후자는 정리 미결이다.

작업 전 프로젝트는 약1.395GB(.git988.5MB+작업 파일406.1MB)였다. 정리 후 객체 pack은157.2MB이며 전체 폴더 용량은 외부 `evidence/final-result.json`에서 확인한다. 백업·격리한 구 Git과 실제 원화는 프로젝트 밖에 계속 존재한다. 이 작업은 로컬 프로젝트 용량 정리이며 서버·다른 클론·외부 복원 자료까지 삭제했다는 의미가 아니다.
