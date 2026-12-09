# 4주차 · 개인용 할 일 관리 앱 My Tasks (`Week04-TodoApp`)

> 제출자 서승하 (243441) · 컴퓨터공학과 3학년 · GitHub [racoon809](https://github.com/racoon809) · 제출일 2026-10-28 · [전체 목차](../README.md)

단계별 프롬프트 전략으로 Claude Code에서 만든 할 일 관리 앱의 **4주차 제출 원본**입니다.
5주차(자동 분류)와 6주차(데스크톱 레이아웃) 고도화 버전은 [`Week05-06-SmartTodo`](../Week05-06-SmartTodo/)에 있습니다.

문서: [PRD.md](PRD.md)(요구사항, 복원 정리) · [PROMPTS.md](PROMPTS.md)(단계별 프롬프트) · [SCREENSHOTS.md](SCREENSHOTS.md)(실행 화면 8장) · [CLAUDE.md](CLAUDE.md)(작업 규칙)

**실습 화면과 시연 영상**

| 대표 실습 화면 | 시연 영상 |
|:---:|:---|
| <img src="screenshots/05_after_reload_persisted.png" alt="새로고침 후 유지" width="280"> | **V5 · 새로고침 후 유지** — `촬영 예정`<br>장면: 일정 추가 → 완료 체크 → F5 → 목록 유지, 입력 폼만 비워짐<br>저장 경로: `Week04-TodoApp/media/demo.mp4` (15~30초, .mp4 H.264, 10MB 이하) |

## 실행
1. [`index.html`](index.html)을 더블 클릭합니다. (Chrome·Edge 권장, 설치·서버 불필요)
2. 처음 열면 빈 목록(0개)으로 시작합니다.
3. GitHub Pages: https://racoon809.github.io/AI-Application-Practice/Week04-TodoApp/

## 교수님 실행 가이드 (단계별)

**사전 요구사항** 웹 브라우저만 있으면 됩니다. 데이터는 브라우저 `localStorage`(`myTasks.*`)에만 저장됩니다.
**진입점** [`index.html`](index.html) · [GitHub Pages](https://racoon809.github.io/AI-Application-Practice/Week04-TodoApp/)

1. `index.html`을 더블 클릭합니다. 빈 목록(0개)으로 시작합니다.
2. 카테고리·우선순위를 골라 할 일을 3~5개 추가하고 1~2개를 완료 체크합니다. 진행률이 함께 바뀝니다.
3. **[공부]** 필터(`Alt+4`)로 공부 항목만 봅니다.
4. 할 일 글자를 **더블 클릭**해 내용·카테고리·우선순위를 고칩니다 (`Enter` 저장, `Esc` 취소).
5. **`F5`로 새로고침** → 목록과 완료 체크가 그대로이고 입력 폼만 비어 있으면 정상입니다.
6. **[완료 항목 삭제]** → 앱 자체 확인 창이 뜹니다. 다크 모드(`Alt+D`)도 켜 봅니다.

| 1. 빈 목록 | 2. 대시보드 | 3. 공부 필터 | 4. 더블 클릭 수정 |
|:---:|:---:|:---:|:---:|
| ![1](screenshots/01_empty.png) | ![2](screenshots/02_tasks_dashboard.png) | ![3](screenshots/03_filter_study.png) | ![4](screenshots/04_inline_edit.png) |
| **5. 새로고침 후 유지** | **6. 삭제 확인 창** | **6. 다크 모드** | **모바일** |
| ![5](screenshots/05_after_reload_persisted.png) | ![6](screenshots/06_clear_confirm_modal.png) | ![7](screenshots/07_dark_mode.png) | <img src="screenshots/08_mobile.png" alt="모바일" width="130"> |

## 파일
| 파일 | 내용 |
|---|---|
| `index.html` | 화면 구조 (대시보드, 검색·정렬, 필터, 입력 폼, 목록, 확인 창) |
| `style.css` | 라이트/다크 테마, 반응형 레이아웃 |
| `script.js` | `SafeStorage` · `TaskStore` · `ToastManager` · `ConfirmDialog` · `TodoApp` 클래스 |
| `PRD.md` · `PROMPTS.md` | 요구사항 · 프롬프트 기록 |
| `SCREENSHOTS.md` · `screenshots/` | 실행 화면 |
| `CLAUDE.md` | 이 폴더 작업 규칙 |

## 새로고침해도 등록한 일정이 남습니다
- 할 일을 추가·수정·완료·삭제할 때마다 브라우저 `localStorage`의 `myTasks.tasks`에 바로 저장합니다.
- 페이지를 열 때 `TaskStore.load()`가 저장된 목록을 다시 불러오므로, **새로고침하거나 브라우저를 껐다 켜도 일정이 그대로 남습니다.** (PRD의 "새로고침 후에도 데이터 유지" 요구)
- 완료 체크 상태, 카테고리, 우선순위, 직접 정렬한 순서까지 함께 저장됩니다.
- 같은 앱을 탭 두 개로 열면 한쪽에서 바꾼 내용이 다른 탭에도 반영됩니다.
- 새로고침할 때 **비워지는 것은 '새 일정' 입력 폼뿐**입니다. 쓰다 만 글자, 카테고리·우선순위 선택값이 남아 다음 일정에 섞이지 않도록 일부러 초기화합니다.
- 서버나 DB가 없으므로 데이터는 그 브라우저에만 있습니다. 다른 사람·다른 브라우저와 섞이지 않습니다.

직접 확인하는 방법

1. 할 일 2~3개를 추가하고 하나를 완료 체크합니다.
2. `F5`로 새로고침합니다.
3. 목록과 완료 체크가 그대로 있고, 입력창만 비어 있는지 확인합니다.

처음 상태로 되돌리려면 **[완료 항목 삭제]**로 지우거나, 시크릿 창에서 열거나, `F12` → Application → Local Storage에서 `myTasks.*` 키를 지웁니다.

## 주요 기능 (5단계 프롬프트)
| 단계 | 기능 |
|---|---|
| 1. 기본 구조 | 할 일 추가 · 완료 체크 · 삭제, 저장 |
| 2. 카테고리·UI | 업무 / 개인 / 공부 분류, 우선순위(높음·보통·낮음), 카테고리 필터 |
| 3. 진행률 대시보드 | 전체 진행률, 카테고리별 진행률, 오늘 추가한 개수, 더블 클릭 수정 |
| 4. 다크 모드·고급 기능 | 다크 모드, 완료 항목 일괄 삭제(확인 창), 단축키, 삭제 실행 취소 토스트 |
| 5. 완성·최적화 | 정렬 6종(최신·오래된·카테고리·우선순위·완료 상태·드래그 직접 정렬), 오늘의 명언, JSON 내보내기/가져오기 |

## 단축키
| 키 | 동작 |
|---|---|
| `Alt + N` | 새 일정 입력 |
| `Esc` | 입력 폼 초기화 |
| `Alt + D` | 다크/라이트 모드 |
| `Alt + 1` ~ `Alt + 4` | 전체 / 업무 / 개인 / 공부 필터 |
| 더블 클릭 또는 `Enter`·`F2` | 할 일 수정 |
| 드래그 손잡이에서 `↑` `↓` | 직접 정렬 순서 이동 |

## 자체 점검
브라우저 개발자 도구(F12) 콘솔에서 `evaluateApp()`을 실행하면 저장소 읽기/쓰기, 새로고침 후 데이터 유지 등 항목별 점검 결과가 표로 나옵니다.

## 시연 영상

| ID | 영상 | 보여 줄 장면 (15~30초) | 같이 볼 스크린샷 | 상태 | 연결 방식 | 영상 링크 | 파일로 넣을 때 |
|---|---|---|---|---|---|---|---|
| V5 | 새로고침 후 유지 | 일정 추가 → 완료 체크 → F5 → 목록 유지, 입력 폼만 비워짐 | [02_tasks_dashboard](screenshots/02_tasks_dashboard.png) · [05_after_reload_persisted](screenshots/05_after_reload_persisted.png) · [06_clear_confirm_modal](screenshots/06_clear_confirm_modal.png) | `촬영 예정` | (업로드 후 선택) | (업로드 후 입력) | `media/demo.mp4` |

영상 넣는 절차와 연결 방식은 루트 README [3장 시연 영상](../README.md#3-시연-영상)과 같습니다. GitHub 업로드 방식은 이 파일 편집 화면에 `.mp4`(H.264, 10MB 이하 권장)를 끌어다 놓아 생기는 `https://github.com/user-attachments/assets/...` 주소를 **이 줄 아래에 한 줄로** 두면 README 안에서 바로 재생됩니다. 그다음 위 표의 상태를 `완료`로 바꾸고, 맨 위 「실습 화면과 시연 영상」 표와 루트 README 3장도 같이 고칩니다.

## 제출·수정 이력

| 구분 | 내용 |
|---|---|
| 흐름 | [3주차](../Week03-DigitRecognition/) → **4주차(이 폴더)** → [5·6주차 스마트 투두](../Week05-06-SmartTodo/) |
| 최초 제출 (2026-10-28) | My Tasks **제출 원본** (5단계 프롬프트 구현) |
| 추가 실습 | 이 앱을 바탕으로 5주차 자동 분류, 6주차 데스크톱 레이아웃을 [Week05-06-SmartTodo](../Week05-06-SmartTodo/)에서 진행. 이 폴더는 원본으로 보존 |
| 2026-12-07 수정 | 없음 (코드 변경 없음) |
| 2026-12-07 추가 | [PRD.md](PRD.md)(**복원 정리**), [PROMPTS.md](PROMPTS.md)(단계 지시는 원문 미보관 → **결과물 기준 요약**), [CLAUDE.md](CLAUDE.md), 스크린샷 8장, 이 실행 가이드 |
