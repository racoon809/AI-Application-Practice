[← 3주차 손글씨 숫자 인식](../Week03-DigitRecognition/SCREENSHOTS.md) · [전체 갤러리](../SCREENSHOTS.md) · [다음: 5~6주차 스마트 할 일 →](../Week05-06-SmartTodo/SCREENSHOTS.md)

# 4주차 · 할 일 관리 앱 My Tasks 실행 화면

PRD를 5단계 프롬프트로 나눠 Claude Code에서 순서대로 구현한 할 일 관리 앱(4주차 제출 원본)입니다.

| 항목 | 내용 |
|---|---|
| 분류 | 웹 앱 (`index.html` + `style.css` + `script.js`) |
| 실행 | `index.html` 더블 클릭 · [GitHub Pages](https://racoon809.github.io/AI-Application-Practice/Week04-TodoApp/) |
| 기술 | HTML, CSS, JavaScript(클래스 구조), localStorage, JSON 내보내기/가져오기 |
| 자세한 설명 | [README.md](README.md) · [PRD.md](PRD.md) · [PROMPTS.md](PROMPTS.md) |
| 시연 영상 | V5 새로고침 후 유지 `촬영 예정` — [README 「시연 영상」](README.md#시연-영상)에서 장면·연결 방법 확인 |

> **촬영 조건** 2026-12-07, Playwright(Chromium) 1280×800, 빈 저장소에서 시작해 할 일 5개(업무 2 · 공부 2 · 개인 1)를 화면에서 직접 입력했습니다. 화면 아래에 잠깐 뜨는 알림(토스트)은 목록을 가리지 않도록 캡처 직전에 지웠습니다.
> **네트워크** 캡처 환경은 외부 인터넷이 막혀 있었습니다. 이 주차는 서버 없이 브라우저 안에서만 동작하므로 기능 화면은 실제와 같고, 차이는 Google Fonts 대신 시스템 글꼴로 표시되는 점뿐입니다.

## 1. 처음 열었을 때 (빈 목록)

![빈 목록](screenshots/01_empty.png)

**확인 포인트** 진행률 0/0 · 카테고리별 0/0 · 빈 상태 안내와 오늘의 명언

## 2. 할 일 추가 후 대시보드 (1~3단계)

카테고리·우선순위를 골라 5개를 추가하고 2개를 완료했습니다. 전체 진행률 `2/5 완료 (40%)`, 카테고리별 진행률, 오늘 추가한 개수가 함께 바뀝니다.

![대시보드](screenshots/02_tasks_dashboard.png)

## 3. 카테고리 필터 (공부)

[공부] 필터(`Alt + 4`)를 누르면 공부 항목만 남습니다.

![공부 필터](screenshots/03_filter_study.png)

## 4. 더블 클릭 수정

할 일 글자를 더블 클릭하면 그 자리에서 내용·카테고리·우선순위를 고칠 수 있습니다. `Enter` 저장, `Esc` 취소.

![인라인 수정](screenshots/04_inline_edit.png)

## 5. 새로고침 후에도 유지

`F5`로 새로고침한 화면입니다. 목록·완료 체크·정렬 순서가 그대로이고, **'새 일정' 입력 폼만 비어 있습니다.** (`myTasks.*` 키에 저장)

![새로고침 후](screenshots/05_after_reload_persisted.png)

## 6. 완료 항목 일괄 삭제 확인 창 (4단계)

[완료 항목 삭제]를 누르면 브라우저 기본 `confirm` 대신 앱 자체 확인 창이 뜹니다.

![삭제 확인 창](screenshots/06_clear_confirm_modal.png)

## 7. 다크 모드 (4단계)

오른쪽 위 스위치 또는 `Alt + D`.

![다크 모드](screenshots/07_dark_mode.png)

## 8. 모바일 (390px)

필터 버튼이 두 줄로 접히고 입력 폼이 화면 폭에 맞춰집니다.

<img src="screenshots/08_mobile.png" alt="모바일 화면" width="300">
