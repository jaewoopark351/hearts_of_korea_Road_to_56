# 2026-12-11 계속개발 원화의 외부 보관소 이관

상태: **외부 원화 이관·저장소 원본 제거 확인 / 범위별 검사 통과 / 전체 정적26 PASS·0 WARNING·기존과 동일한88 ERROR**. 전체 validator는 exit1이며 전체 통과가 아니다. 현재 원화 위치·소스 읽기·잠금·보관 지침을 검토·변경·재생성·검증하기 전에 이 기록, [보관 스킬](../skills/hok-rt56-artwork-source-storage/SKILL.md), [개발 자료 안내](../HOK_DEVELOPMENT_ARTIFACT_ARCHIVE.md)를 읽는다. 이전 [아이콘 이식](2026-12-11-continuation-ai-icons-port.md)의 저장소 내부 원화와 검사 결과는 그 작업 당시의 이력이다.

## 승인 범위와 입력

사용자는 프로젝트 용량 확인 후 약834MB의 PNG 원화·보조 입력을 `C:/hoi/test/<작업ID>/`로 실제 이전하고 AGENTS.md·SKILL.md를 수정하도록 승인했다. 이 작업은 해당 원화 집합의 보관 위치와 그 소유 도구·문서의 참조만 변경한다. 게임용 DDS385개·GFX·콘텐츠·게임플레이·언어·지도·기존 세 source cache는 보존한다. 별도 Git 이력 재작성·정리·커밋·푸시·업로드를 수행하지 않는다.

| 기준 | 이번 관측·역할 |
|---|---|
| 호환판 | `C:/hoi/hearts_of_korea_Road_to_56`, `feat/korean-focus-update-20260922@6426a0a202e8bcc855dbe73a5d46376e1869b74d`, 작업 전 clean |
| 원본 HOK | 읽기 전용 `C:/hoi/hearts_of_korea`, `7559fbe568bce3cd2f23c95df81087319e2a6c1c`. 작업 전부터 `AGENTS.md`에 별도 사용자 변경이 있어 그대로 보존 |
| RT56·게임 | Workshop820260968, manifest8476489809038358872. 설치 선언 `Operation Postern v1.20.2.0.25c1 (1ca0)`이며 이번 게임 실행 결과가 아님 |
| 작업·증거 | `C:/hoi/test/hok-rt56-artwork-20261211-01/`. `helpers/`·`evidence/`는 이번 작업 출력, `sources/`는 유지하는 감사된 이미지 입력 |
| 이전 대상 | PNG345개(선택 생성341·보조 편집 입력4)+원본README1개, 총346파일·833,907,297바이트. 다른 과거 미리보기·초상·캐시·donor는 이전하지 않음 |

## 이전·이후 경로와 역할

| 역할 | 경로 |
|---|---|
| 이전 저장소 원본 | `C:/hoi/hearts_of_korea_Road_to_56/docs/upstream/hok-continuation-icons-20261211/source/src/artwork/HOK_CONTINUATION/ai_icon_rework/` |
| 새 유지 소스 | `C:/hoi/test/hok-rt56-artwork-20261211-01/sources/src/artwork/HOK_CONTINUATION/ai_icon_rework/` |
| 파일·디렉터리·해시 목록 | 외부 `evidence/source-manifest.json`. 기존 경로, 새 경로, 상대 이름·개별 크기·SHA-256·수정 시각과 디렉터리 목록 |
| 소스 읽기 소유자 | `tools/upstream_continuation_icons.py`와 `tools/hok_continuation_icons_lock.json`의 `external_artwork` |
| 기존 출처·prompt | [선택 capsule](../upstream/hok-continuation-icons-20261211/README.md)의 donor manifest·generation records. 기존 상대 경로는 출처 식별자로 유지 |
| 작업 전 사본·목록 | 외부 `evidence/before/`, `evidence/baseline.json`, `evidence/repository-before.json`. 원화를 다시 복제하는 별도 백업 트리가 아님 |

원본의 저작자·생성 도구·prompt·참조 입력·원화 해시·DDS 대응은 유지한다. PNG를 재생성·재압축·변환하지 않는다. 원본README도 고정 입력이므로 원시 바이트를 유지하며 그 안의 옛 상대 링크는 위 대응표와 현재 프로젝트 기록으로 해석한다. 외부 `sources/`는 상위 이름이 `test`여도 폐기 가능한 시험 자료가 아니다.

## 도구와 지침의 변경

현재 잠금의 기존1,120개 `source_files` record와 snapshot 식별자·크기·SHA-256을 바꾸지 않는다. 이 중 정확한 `src/artwork/HOK_CONTINUATION/ai_icon_rework/`346개만 새 외부 root/prefix mapping을 통해 읽는다. 나머지774개 선택 입력과 before/after·원장 입력은 기존 capsule에 남는다. canonical346-record inventory SHA-256은 `9a11ff3645dbbc89a0065b6efced1fa5bbc81fdc36142933358b5363f5347425`다.

외부 읽기는 고정 경로·정확한 대소문자·containment·symlink/junction·원래 해시를 확인한다. 누락되거나 변조되면 명시적으로 실패하며 donor·저장소 사본으로 조용히 되돌아가지 않는다. 일반 파일 읽기를 전역 치환하거나 원래 출처 핀 검사를 완화하지 않는다. 게임 sprite와 DDS 경로는 외부 보관 위치를 참조하지 않는다.

AGENTS.md와 새 로컬 SKILL.md는 원화/보조 입력의 외부 `sources/` 보존과 runtime 로컬 보관을 구분한다. AGENTS의 원장 행은 기존 `build_integration_manifest.build_documentation_csv`가 담당하는 `output_sha256` 한 셀만 갱신한다. 기존 아이콘 원장 및 과거 계약은 보존하면서 정확한 문서 해시 후속을 역변환한다. 소스 인덱스·도구 인덱스에는 현재 보관 위치와 담당을 연결하며 기존 기능 위치·출력 해시·과거 소유자 이력은 보존한다.

## 실제 확인과 완료 경계

| 확인 | 실제 결과·증거 |
|---|---|
| 원본 유지 복사 | `evidence/copy-verification.json`:346파일·833,907,297바이트의 경로/대소문자·크기·SHA-256·디렉터리 불일치0. 이 시점에는 저장소 원본 유지 |
| 독립 제거 전 재대조 | `evidence/independent-copy-review.json`:13 PASS /0 FAIL. 실제 양쪽 파일·디렉터리·연결 경로·원래346개 source pin, runtime1,989파일·runtime manifest 보존 확인 |
| 제거 직전·이후 | `evidence/verification-before-remove.json`·`relocation-record.json`:최종 절대 경로가 승인된 root 내부의 정확한 leaf인지 확인하고 양쪽346개를 다시 해시 대조한 뒤 native PowerShell `Remove-Item -LiteralPath`로 그 leaf만 제거. 원본 부재·외부346파일/833,907,297바이트·해시 불일치0 확인. 기록된 제거 후 시각은 UTC2026-12-11T13:08:14.3844156Z |
| 독립 제거 후 확인 | `evidence/independent-after-review.json`:9 PASS /0 FAIL. 저장소 원본 부재, 외부 파일·디렉터리·원래 해시, runtime1,989파일·manifest 보존 재확인 |
| 읽기·실패·과거 계약 | `reader-contracts-pre-delete.json`:369 PASS /0 FAIL, 독립 `independent-resolver-review.json`:377 PASS /0 FAIL.346개 실제 외부 읽기·기존1,120개 핀·426출력 재현, 누락·변조·대소문자·경로 이탈·다른record 거부, donor/저장소 fallback 부재와 정확한 문서 원장 후속 확인. 실제 누락/손상 시험은 별도 외부 fixture에서 수행 |
| 원장·조립 공개 입구 | 제거 후 `evidence/scoped-checks.json`:6 PASS /0 FAIL. 현재 raw·현재 ledger·기존 documentation-only·native refactor-only·잠수함 history ledger·runtime assembly CLI 모두 exit0. AGENTS 한 해시 셀은 기존 문서 소유 도구로 반영. 전체227조립 출력·12,609조각·0 stale |
| 최종 범위·출처 | `evidence/independent-final-scope-review.json`:17 PASS /0 FAIL. 수정13·추가2·승인 원화 삭제346 경로와 정확히 일치, 기존1,947개 소스 인덱스 행·기능 대응·출력 해시·module metadata·cache21개 보존. 원장2,012행의 AGENTS `output_sha256` 한 셀만 변경하고 다른2,011행 원시 바이트 보존. Git HEAD·index는 작업 전 상태 유지 |
| 전체 정적 | `evidence/validation-after.log`:26 PASS /0 WARNING /88 ERROR, exit1,412.75초. `validation-comparison.json`은 앞선 같은날 아이콘 이식 결과와 ERROR 원문88개 전체 일치·추가0·제거0을 확인. 비교는 이전 실행이며 이번 수정 직전 다시 실행한 동결 기준선이 아니다. 기존 host/schema 지문 차이·현지화 중복 등의88오류를 해결한 작업이 아님 |
| SKILL 확인 | 기존 번들 `quick_validate.py`는 Python 환경의 PyYAML 부재로 실행 차단. `evidence/skill-quick-validate.log` 보존, 새 의존성 설치 없음. `independent-guidance-review.json`의 별도 수동 검토에서 기본frontmatter·이름·링크15개 누락0·역할/승인 경계와 제거 순서를 확인. 이를 번들 자동 validator 통과로 표시하지 않음 |
| 실제 게임 | 미실행. 이번 변경은 원화 입력 위치이며 runtime·게임 설정·로그·저장을 쓰지 않음 |

Git checkout은 외부 원화를 전달하지 않는다. 다른 PC에서 소스 검사나 재생성을 수행하려면 등록된 경로에 같은346개 입력과 해시를 확보해야 한다. 누락 상태에서 기존 고정 입력을 임의 대체하거나 source pin을 수정하지 않는다. 게임은 저장소의 완성 DDS/GFX를 읽지만, 개발 소스 검사에는 외부 원화가 계속 필요하다.

처음 저장한 `.ps1` 파일 실행은 이 PC의 실행 정책 때문에 검증·제거 실행 전에 차단됐다. 정책을 변경하지 않고 동일한 native PowerShell 검증·제거 명령을 직접 실행해 위 결과를 얻었다. 차단된 파일 호출을 성공한 제거로 기록하지 않는다. 보관 스킬의 제거 단계도 resolver·잠금·문서 준비와 최종 재대조 뒤에 오도록 독립 읽기 검토에서 순서를 명확히 했다.

Steam ACF 전체 파일 해시는 작업 중 바뀌었다. 최초 독립 보존 검사15 PASS/1 FAIL은 `independent-final-scope-review-first.json`에 남긴다. 기준선에 보존한 RT56 두 블록과 현재를 대조하면 차이는 두번째블록의 `timetouched`1796988644→1796991627뿐이며 installed/latest manifest8476489809038358872·size·timeupdated·subscribedby는 같다. 다른7개 외부 관측 입력은 기준선과 바이트 동일하다. ACF 전체 보존이나 저장하지 않은 다른 Workshop 블록의 동일성을 주장하지 않는다.

작업 전 파일 크기 합계는 `.git` 포함2,227,195,098바이트, 제외1,239,932,662바이트였다. 제거·지침 갱신 후 측정은 `.git` 포함약1.393GB이며 그중 `.git`987,262,436바이트는 그대로다. 문서/metadata 추가분 때문에 순감소와 원화833,907,297바이트가 정확히 같지는 않다. 마지막 문서 보완의 소량 증가는 최종 용량 증거와 구분한다. 이미 커밋한 원화의 Git 객체는 남으며 이번에 Git pack·이력·원격을 삭제하거나 재작성하지 않는다.

기존 Python cache21파일·1,088,888바이트는 정리 미결로 보존한다. 과거 검수 PNG·다른 원화·기존 세 활성 cache로 범위를 넓히지 않는다. D08/D20/D22의 고정 입력→담당 resolver→동일 출력·한정 역변환이라는 관계는 같고 물리 원화 위치만 바뀌므로 관련 설명을 갱신하며38개 Mermaid 정본·다크 파생물·갤러리·manifest는 유지한다.

## 같은 날의 문서 전용 지침 후속

원본 문서 검토 후 사용자가 별도로 승인한 로그 검토·테스트 종료 지침 보완은 [도입·범위 기록](../HOK_LOG_REVIEW_SKILL.md)을 따른다. 그 작업에서 AGENTS의 현재 문서 해시와 대응 원장 한 셀을 갱신하며, 기존 `documentation_successor`의 원본 기준·담당·이 기록 연결은 유지한다. 위 원화 이전과 당시 검증 결과는 역사적 기록으로 보존하고 외부 원화·내용 핀·runtime 출력은 다시 변경하지 않는다.
