# 계속개발 아이콘 AI 원본

2026-12-11에 계속개발 추가 콘텐츠용으로 제작한 PNG 원본이다. 생성 도구는 내장 `image_gen.imagegen`이며 실제 모델 식별자는 도구에서 제공하지 않았다. 사람이 그린 원화나 공개 소재 다운로드로 표시하지 않는다. 원작자·기존 외부 소재의 크레딧과 이번 AI 제작 기여는 구분한다.

파일별 프롬프트·참조 입력·선택 원본 해시·수정 이력·콘텐츠 ID·새 sprite·최종 DDS 대응은 [현재 자산 manifest](../../../../docs/data/HOK_CONTINUATION_AI_ICON_REWORK_MANIFEST.json)에 기록한다. 작업 기준·원작 제외·실제 검증과 남은 한계는 [구현 기록](../../../../docs/incidents/2026-12-11-continuation-ai-icon-rework.md), 최초 제작 기준은 [계획](../../../../docs/HOK_CONTINUATION_AI_ICON_REWORK_PLAN.md)을 읽는다. 과거 제작 기록을 이번 그림의 생성 출처로 바꾸지 않는다.

선택 PNG는 생성 원본과 같은 바이트로 보존한다. 일부 교정 전 PNG는 후속 AI 편집의 참조 입력으로 보존하며, 런타임에서 직접 읽지 않는다. 미채택 CNDP 지역 시안·시험 비교표·변환 helper·검사 보고서·백업은 저장소 밖 `C:\hoi\test\ai-icon-rework-20261211-01\`에 둔다.

런타임에는 `gfx/interface/{goals,ideas,decisions}/HOK_KOR/ai_rework/`의 알파 포함 BGRA32 DDS를 사용한다. 변환은 투명 경계 자르기·비율 유지 축소·형식 변환이며, 실제 강화판에만 기존 DDS의 정확한 I·II·III 배지 픽셀을 보존한다. 이 배지는 AI가 그린 글자로 기록하지 않는다. 이전 DDS·sprite와 원작/공유 소비자는 보존한다.
