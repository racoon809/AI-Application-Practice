# CLAUDE.md · Week02-Portfolio

이 폴더에서 작업하는 Claude Code에게 주는 안내입니다. 저장소 공통 규칙은 [`../CLAUDE.md`](../CLAUDE.md)를 따릅니다.

## 프로젝트
- 2주차 「프리랜서 마케터 포트폴리오」 원페이지 — PRD(5W1H) → 뼈대·기능·디자인·점검 4단계로 제작
- 파일: `index.html`(구조 + 동작 스크립트), `style.css`(디자인·반응형·다크 모드)
- 문서: `PRD.md`(기획서, 섹션 ID 정의), `PROMPTS.md`(단계별 프롬프트), `README.md`, `SCREENSHOTS.md`
- 인물 '오리너구리'와 수치는 강의자료의 실습용 가상 데이터

## 실행·확인
- 실행: `index.html`을 브라우저로 열기 (서버·빌드 없음)
- 화면 다시 찍기: 저장소 루트에서 `python tools/capture_screenshots.py w2`
- 자동 테스트는 없음. 변경 후 PRD 7장 완료 기준을 다시 확인: 9개 섹션 ID, 내부 링크, 360px 가로 스크롤 없음, 케이스 필터, 폼 검증

## 작업 규칙
- 섹션 ID는 PRD 3장의 9개(`#main-navigation` ~ `#site-footer`)를 바꾸지 말 것. 바꿔야 하면 PRD를 먼저 고친다
- 외부 라이브러리·CDN 스크립트 금지 (차트는 SVG 직접 작성). 글꼴만 Google Fonts 허용, 없어도 시스템 글꼴로 표시되어야 함
- `hidden` 속성으로 숨기는 요소에 `display`를 지정하면 `[hidden] { display: none; }` 규칙도 함께 둘 것 (2026-12-07 케이스 필터 버그의 원인)
- 다크 모드 설정 키는 `pf.theme` 하나만 사용
- 화면을 바꾸면 `SCREENSHOTS.md`와 `screenshots/`도 갱신
