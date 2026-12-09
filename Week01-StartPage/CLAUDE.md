# CLAUDE.md · Week01-StartPage

이 폴더에서 작업하는 Claude Code에게 주는 안내입니다. 저장소 공통 규칙은 [`../CLAUDE.md`](../CLAUDE.md)를 따릅니다.

## 프로젝트
- 1주차 「나만의 시작 홈페이지」 — 원래 claude.ai 아티팩트로 만든 결과물을 저장소에 옮긴 것
- 단일 파일 `index.html` (HTML + `<style>` + `<script>`), 빌드·서버·패키지 없음
- 문서: `README.md`(실행·게시), `PRD.md`(요구사항, 사후 정리), `PROMPTS.md`(사용한 프롬프트), `SCREENSHOTS.md`(실행 화면)

## 실행·확인
- 실행: `index.html`을 브라우저로 열기
- 화면 다시 찍기: 저장소 루트에서 `python tools/capture_screenshots.py w1` (`--online`이면 실시간 날씨·뉴스)
- 자동 테스트는 없음. 변경 후 확인: 검색 → 새 탭, 지역 변경 → 날씨 갱신, 할 일 추가 후 새로고침 유지, 창 폭 400px에서 1열

## 데이터·외부 연결
- `localStorage` 키는 `start.*` 접두사만 사용
- 외부 API: Open-Meteo(날씨), Hacker News(뉴스) — 키가 필요 없는 공개 API만 사용
- 요청이 실패하면 반드시 대체 화면(예시 데이터 / 뉴스 사이트 바로가기)과 안내 문구를 보여 줄 것

## 작업 규칙
- 한 파일 구조를 유지하고 외부 라이브러리를 추가하지 말 것 (아티팩트에 그대로 붙여 넣을 수 있어야 함)
- 외부에서 받은 문자열은 `textContent`로만 출력하고, 링크는 `safeUrl()`로 검사
- 화면 구조를 바꾸면 `SCREENSHOTS.md`와 `screenshots/`도 다시 갱신
