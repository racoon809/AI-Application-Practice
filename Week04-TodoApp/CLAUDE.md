# CLAUDE.md · Week04-TodoApp

이 폴더에서 작업하는 Claude Code에게 주는 안내입니다. 저장소 공통 규칙은 [`../CLAUDE.md`](../CLAUDE.md)를 따릅니다.

## 프로젝트
- 4주차 「My Tasks」 할 일 관리 앱의 **제출 원본** — 5단계 프롬프트로 구현
- 고도화(자동 분류, 데스크톱 레이아웃)는 `../Week05-06-SmartTodo/`에서 진행하므로, 이 폴더는 버그 수정과 문서 보완만 할 것
- 실습 당시 `/init`으로 만든 CLAUDE.md는 5~6주차 폴더로 옮겨 이어서 사용했고, 이 파일은 2026-12-07 문서 정비 때 새로 작성

## 파일
- `index.html` — 화면 구조 (대시보드, 검색·정렬, 필터, 입력 폼, 목록, 확인 창)
- `style.css` — 라이트/다크 테마, 반응형
- `script.js` — `SafeStorage` · `TaskStore` · `ToastManager` · `ConfirmDialog` · `TodoApp` 클래스 (`// Step 1~5` 주석이 PRD 단계와 대응)
- 문서: `README.md`, `PRD.md`(복원 정리), `PROMPTS.md`, `SCREENSHOTS.md`, `screenshots/`

## 실행·확인
- 실행: `index.html`을 브라우저로 열기 (`file://`에서도 동작해야 함)
- 자체 점검: 개발자 도구 콘솔에서 `evaluateApp()`
- 화면 다시 찍기: 저장소 루트에서 `python tools/capture_screenshots.py w4`
- 핵심 회귀 확인: 할 일 추가·완료 → 새로고침 → 목록 유지 + 입력 폼만 비어 있음

## 데이터
- `localStorage` 키: `myTasks.tasks`, `myTasks.settings`, `myTasks.backup` (`myTasks.*` 외 키 사용 금지)
- 새로고침 때 할 일은 복원하고 입력 폼은 비우는 동작을 유지할 것 (PRD 1단계 요구)

## 작업 규칙
- ES 모듈 `import` 금지 (`file://` 실행 유지), 외부 라이브러리 금지
- 사용자 입력은 `textContent`/`value`로만 출력, `innerHTML` 금지
- 브라우저 기본 `alert/confirm` 대신 `ToastManager`, `ConfirmDialog` 사용
- 파일 머리 주석의 `Updated` 줄에 날짜·시간과 변경 내용을 추가
