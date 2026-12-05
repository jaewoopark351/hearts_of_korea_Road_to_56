# 2026-12-06 Yamato 영어 의미 검토 후속

상태: **한 키 의미 교정·소스/생성 계약 확인 / 실제 RT56 화면 미검증**.

최신 한국어 `KOR_revenge_yimjin_desc`는 이전의 “야마토 민족” 대신 나라를 가리키는 “야마토”를 사용한다. `HOK_JAP_democratic.22.d`의 같은 나라 환유도 대조했다. 영어에 남아 있던 `the Yamato people`을 `Yamato`로 바꿔 원문의 대상을 보존했다. 다른 서술·논조·인명·기술 토큰과 게임 효과는 유지한다.

앞선 [78값/언어 이식](2026-12-06-hok-prose-update-port.md)의 선택 영어 사본과 `hok_prose_refresh_lock.json`은 변경하지 않았다. 이 후속은 현재 일반판 영어의 교정값을 별도 [유지 입력](../upstream/hok-english-prose-review-20261206/README.md), [잠금](../../tools/hok_english_prose_review_lock.json), [생성 계층](../../tools/english_prose_review.py)으로 고정한다. 과거 선택 사본의 `people`을 몰래 덮어쓰지 않는다.

실제 편집 원본은 `src/runtime/presentation/localisation/english/korea_focus_l_english/neutral_diplomacy/010.part`이며 공통 조립기가 기존 `localisation/english/korea_focus_l_english.yml`을 생성한다. 새 prose 계층은 정확한 검토 후속을 최종화하고 역사 검사에서는 확인된 후속 바이트만 역변환한다. 원장은 해당 한 행의 최종 해시·근거만 갱신하고 현재 source-index 한 행과 별도 도구 소유권을 기록한다. 기존 원본·잠금·한국어·게임플레이·지도·이미지는 보존한다.

검증 근거는 `C:/hoi/test/hok-english-translation-anime/2026-12-06-source-update/rt56/yamato-review-fix/`에 둔다. 새 review와 현재 prose 및 앞선 alignment의 출력·원장 검사 6종이 통과했고, 공통 조립은 227출력·12,609조각·0 stale이다. 한 값·한 조각·한 원장 행의 정확한 변경, 미등록 바이트 거부와 역사 입력 보존을 포함한 표적 확인 30개가 통과했다. 기록한 13,925개 파일에서 새 검토 입력 자체를 제외하고 바뀐 현지화/조각은 지정한 두 파일뿐이다. 이전 전체 검사나 게임 관측을 이번 한 키의 새 실행 검증으로 세지 않는다. 게임 실행·설정 변경·커밋·푸시는 수행하지 않는다.
