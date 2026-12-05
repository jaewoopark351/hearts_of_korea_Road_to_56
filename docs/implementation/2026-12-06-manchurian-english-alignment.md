# 2026-12-06 명시 승인에 따른 만주 영어 본문 정렬

상태: **영어24설명 반영·정적/생성 계약 확인 / 실제 게임 UI 미검증**.

사용자는 일반판과 다른 문구를 맞추는 요청에서 “RT56 추가 안내를 삭제해 맞추기”를 선택했다. 이 최신 명시 승인은 이번24개 영어 설명의 추가 대상 주 목록·전체 소유/완전 통제 안내를 보존하던 원문 대조 원칙에 한정된 예외다. 설명 끝의 ` Target states: $STATE_...$. All target states must be owned and fully controlled.`만 제거하고 나머지 본문을 일반판 영어24값과 동일하게 유지한다. 이 판단을 다른 원문 안내의 생략 승인으로 일반화하지 않는다.

대상은 `HOK_KOR_manchurian_followup_l_english.yml`의 중점 설명20개와 결정 설명4개다.18개 값은2주,6개 값은8주를 열거하므로 해당 suffix에서만 state-name 치환84개가 의도적으로 사라진다. 본문의 비용·기간·동시 진행·취소·환급·기관 수명 안내와 다른 토큰은 유지한다. 실제 소유·완전 통제·취소 조건, 한국어 전체와 gameplay·map·지리 ID는 변경하지 않는다. 항공 연구의 RT56 `STATE_1144`와 RagnaROK 미지원 옵션 차이2키는 그대로이며 일반판 영어 저장소도 수정하지 않는다.

실제 편집 원본은 기존 `focus_text/001.part`와 `decision_text/004.part`다. 공통 조립기가 기존 영어1출력을 생성한다. [후속 도구](../../tools/english_manchurian_alignment.py)·[새 잠금](../../tools/hok_english_manchurian_alignment_lock.json)·[유지 입력](../upstream/hok-english-manchurian-alignment-20261206/README.md)이 정확한 선조/최종·24값·승인된 suffix 및 토큰 제거를 고정한다. 기존prose/review 말단은 이 후속을 적용하고 역사 검사에서는 정확히 증명된 바이트만 역변환한다. 기존capsule과36lock, 과거baseline 및 앞선 미커밋 prose·Yamato 검토를 보존한다. 원장은1행의 최종 해시·근거만 갱신하고 source-index1행 및 최신 도구 metadata를 기록한다.

새 Manchurian 계층과 기존prose/review·alignment의 출력·원장 검사8종이 모두 통과했고 공통 조립은227출력·12,609조각·0 stale이다. 한 파일24값·두 조각·한 원장 행의 범위 보존, 기존36lock 및 역사capsule 보존, 미등록drift 거부와 공개finalizer의 재생성을 포함한42개 표적 확인이 통과했다. 독립 현지화 대조에서도24값·84개 승인 토큰 외의 차이가 없고, 공통2,943키 중 남은2키만 앞서 명시한 판별 예외임을 확인했다. 실제 게임·UI·효과·저장·장기/다른 DLC는 이번에 실행하지 않으며, 기존 전체 검사 오류를 해결했다고 주장하지 않는다. Git commit·push·배포·사용자 설정 변경도 수행하지 않는다. 구조도는 이미 설명하는 정확한 후속/역변환/원장과 기존키 소비 관계가 같아 원본·다크파생물을 유지한다.

초기 공개finalizer 검사에서는 prose 계층의 소유4경로 밖 fallback이 뒤의review/Manchurian 계층을 우회하여 과거 suffix를 되살릴 수 있는 결함을 발견했다. 해당fallback 한 줄을 기존 `review_finalize`로 위임하고 최신 도구 metadata를 갱신했다. review·prose·English alignment·ideological·December의 대표5공개체인에서 선조의 최종화와 최종값 멱등을 다시 확인했다. 최초실패는 `history/first-terminal-fixture-failure.json`, 수선 전 CLI근거는 `history/checks-before-terminal-fix/`, 최종42확인은 `generation-and-preservation-review.json`에 구분했다.

검증 근거와 작업 전 사본은 `C:/hoi/test/hok-english-translation-anime/2026-12-06-variant-text-alignment/rt56/`에 있다. 코드파일을 새 외부 일회성 helper로 만들지 않았으며 유지 capsule은 재현 입력으로 구분한다.
