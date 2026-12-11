# HOK×RT56 로그 검토 스킬과 지침 도입 기록

기록일: **2026-12-11, Asia/Seoul**. 사용자가 원본 AGENTS.md·SKILL.md 검토 후 문서만 수정하도록 승인한 후속이다. 호환판 작업 기준은 `feat/korean-focus-update-20260922@adc66c8e07589aa24a45a6a9af0cbb034b891ceb`이며 시작 작업 트리는 clean이었다.

## 적용 조건과 유지 위치

실행 로그를 검토하거나 오류 원인을 귀속하기 전에 [호환판 로그 검토 스킬](skills/hok-rt56-log-review/SKILL.md)을 읽는다. 원본 출처·RT56 적용 차이·이번 작업 범위를 추적할 때는 이 기록을 읽는다. [AGENTS.md](../AGENTS.md)의 조건부 필독으로 적용하며, 기록을 읽는 것만으로 시험·수리·설정 변경·프로세스 조작을 승인하지 않는다.

| 위치 | 역할 |
|---|---|
| `C:/hoi/hearts_of_korea/.agents/skills/hok-log-review/SKILL.md` | 읽기 전용 donor 원본. 이동·수정하지 않음 |
| `C:/hoi/hearts_of_korea/docs/HOK_LOG_REVIEW_SKILL.md` | donor 자체의 개인 스킬→프로젝트 스킬 이동 기록. 호환판에서 수행한 이동 이력이 아님 |
| `C:/hoi/hearts_of_korea_Road_to_56/docs/skills/hok-rt56-log-review/SKILL.md` | 새로 유지할 호환판 기준 문서. 프로젝트의 기존 `docs/skills/` 배치와 조건부 필독 방식을 따름 |

이 도입은 원본 파일의 복사·이동이나 사용자 전역 스킬 설치가 아니다. `.agents/`의 자동 탐색·Git 제외 규칙을 변경하지 않으며 실행 중인 도구의 자동 스킬 선택을 검증한 것으로 쓰지 않는다.

## 원본 출처

읽기 전용 원본은 `C:/hoi/hearts_of_korea`, HEAD `d9bcf5b3441350c332ab94e2767a0f2b5b4cc559`이다. 아래 해시는 이번에 실제 읽은 파일의 SHA-256이며 원본의 과거 runtime 결과를 호환판의 관측으로 가져오지 않는다.

| 원본 문서 | SHA-256 |
|---|---|
| [AGENTS.md](../../hearts_of_korea/AGENTS.md) | `AB776A0EEC9D4D7CCC05F62F86FBAB2675F1FE57B217DC5687314A970A94C542` |
| [로그 검토 SKILL.md](../../hearts_of_korea/.agents/skills/hok-log-review/SKILL.md) | `C1D4C4443604294A88CC383176B02A3C870F5EC9AC62E9B5EC99B844D8D6281C` |
| [스킬 위치 기록](../../hearts_of_korea/docs/HOK_LOG_REVIEW_SKILL.md) | `C7356F8DC017A27C6F74CFAC00A6C9AA2747A0A2A047A9A3D830ACA0D243E5BA` |
| [런타임 편집 안내](../../hearts_of_korea/docs/HOK_RUNTIME_SOURCE_LAYOUT.md) | `C942A9A4C7BAA09D7D5A1913BFE3B07C91F7A83B3E0A7D3BF986441AF0A02344` |

원본 AGENTS의 로그 필독 연결·테스트 세션 종료 절차·런타임 편집 안내 필독 행과 로그 스킬의 공통 절차를 선택 적용했다. 원화 외부 보관 규칙은 앞선 [원화 이전 기록](implementation/2026-12-11-artwork-source-relocation.md)에 이미 반영돼 이번에 다시 옮기지 않았다.

## 호환판 적용과 유지한 경계

- 공급 파일, 실패 원인, 대조 재현을 별도 판정한다. 호환판·고정 donor·정확한 RT56·대상 바닐라를 네 방향으로 비교하며 기본 실행 대조는 RT56 단독과 최소 호환판 구성이다. 언어·번역·DLC·실행 상태의 차이도 기록한다.
- 원본의 2026-11-06 일본·몽골 등 사례와 원본 단독 대조 결과는 현재 호환판의 증거나 고정 제외 목록으로 도입하지 않는다. 해당 사례를 추적해야 할 때만 원본 기록의 당시 조건으로 읽는다.
- [변경 영향 절차](HOK_CHANGE_COVERAGE_REVIEW.md), [현지화 스킬](skills/hok-rt56-localisation-review/SKILL.md), [주 참조 스킬](skills/hok-rt56-state-reference-review/SKILL.md)은 실제 로그·원인 검토가 관련될 때 새 로컬 스킬을 읽도록 연결한다. donor 스킬의 자동 적용을 가정하지 않는 기존 원칙은 유지한다.
- 테스트 종료 규칙은 승인된 테스트에서 띄운 해당 프로세스·증거 보존·종료 확인에 한정한다. 원본의 임시 playset·설정 변경 자동 허용이나 포괄적인 Steam 재시작 권한은 가져오지 않는다. 설정 변경·복원은 호환판 AGENTS 14절의 별도 승인·백업 경계를 따른다. 사용자 세션과 무관한 작업을 중단하지 않는다.
- 이미 존재하는 [런타임 편집 안내](HOK_RUNTIME_SOURCE_LAYOUT.md)를 AGENTS 필독표에 직접 연결한다. 새 조립 구조를 다시 도입하거나 생성 출력의 편집 권한을 확대하지 않는다.
- 런타임 편집 안내와 [문서 인덱스](README.md)의 손상된 12월 10일 소개 문단은 [기존 구현 기록](implementation/2026-12-10-korean-submarine-history-port.md)의 시작 기술·설계 소유권과 당시 검증 범위로 복구했다. 이전 donor commit은 당시 출처로 남긴다.

## 문서 해시와 기존 생성 소유권

AGENTS 수정에 필요한 메타데이터는 기존 [아이콘 잠금](../tools/hok_continuation_icons_lock.json)의 `documentation_successor.sha256`와 [생산 원장](audits/2026-09-06-production-file-classification.csv)의 `AGENTS.md` 행 `output_sha256`만 현재 파일 해시로 맞췄다. 이전 현재 해시는 `c4d8c21f3a23a0dbb202b55ce938ee4429e6516f00df198b75c16cf3e0a0df7c`, 이번 해시는 `19c111fbad11759e8f8af1aefdd70abb7479bafee6877c9ac60c1cbae092c0c5`다.

기존 `documentation_successor.before_sha256`·담당 `build_integration_manifest.build_documentation_csv`·원화 이전 기록 연결과 모든 source/content 핀은 유지한다. 생성 도구 코드를 바꾸거나 원장 전체를 재생성하지 않는다. 두 해시 셀의 수동 동기화와 실제 문서 바이트 해시 확인은 생성 도구 실행·계약 검증의 통과 결과가 아니다.

## 실제 확인과 남은 범위

파일 내용·diff·상대 링크와 새 스킬의 front matter를 읽어 확인하고, 독립 읽기 검토로 RT56 대조·귀속 분리·설정 승인 경계를 확인했다. donor 파일의 해시와 작업 기준을 기록했다. 도입 기록의 링크도 실제 대상 위치와 대조했다.

새 시험·진단·백업·보고서 파일이나 외부 작업 디렉터리를 만들지 않았다. 게임·스킬 검증 스크립트·생성 도구·테스트·렌더·브라우저·프로세스 조작을 실행하지 않았고 Git index·이력·커밋·푸시·배포를 변경하지 않았다. 기존 원화와 source cache도 그대로다. 로그 검토 절차의 실제 실행과 테스트 종료 동작은 이번 문서 작업에서 검증하지 않았다.

게임 호출·scope·초기화·생성 관계는 변하지 않아 기존38개 Mermaid 정본·다크 파생물·갤러리·manifest를 의도적으로 유지하고 렌더하지 않는다. 이번 문서 읽기 확인은 실제 게임 UI·진행·저장 검증이 아니다.
