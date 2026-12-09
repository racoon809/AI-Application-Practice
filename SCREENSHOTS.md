# 실행 화면 갤러리 · 인공지능활용실습 1~8주차

프로그램을 설치하거나 실행하지 않아도 각 주차 결과물이 어떻게 동작하는지 화면으로 확인할 수 있습니다.
주차별 상세 화면과 확인 포인트는 각 섹션의 **화면 자세히 보기** 링크(주차 폴더의 `SCREENSHOTS.md`)에 있습니다.

[← 전체 안내(README)로 돌아가기](README.md)

| 항목 | 내용 |
|---|---|
| 촬영일 | 2026-12-07 |
| 웹 앱 | Playwright(헤드리스 Chromium)로 `index.html`을 `file://`로 열고 실제로 클릭·입력하며 캡처 — [`tools/capture_screenshots.py`](tools/capture_screenshots.py) |
| 데스크톱 앱 | 3주차 Tkinter 창을 Xvfb(가상 화면)에서 띄우고 마우스 이벤트로 숫자를 그려 캡처 — [`tools/capture_desktop_week03.py`](tools/capture_desktop_week03.py) |
| 캡처 환경 제약 | 외부 인터넷 차단: 글꼴은 시스템 글꼴, 1주차 날씨·뉴스는 앱의 오프라인 대체 화면. 3주차 데스크톱은 MNIST 다운로드 대신 웹 버전의 학습 가중치를 변환해 사용 (자세한 내용은 각 주차 문서) |
| 다시 찍기 | `python tools/capture_screenshots.py` (특정 주차만: `w1`~`w7`) · `xvfb-run -a python tools/capture_desktop_week03.py --use-web-weights` |

## 한눈에 보기

| 주차 | 결과물 | 분류 | 화면 수 | 상세 | 시연 영상 |
|---|---|---|:---:|---|---|
| 1 | 나만의 시작 홈페이지 | 웹 | 6 | [보기](Week01-StartPage/SCREENSHOTS.md) | V1 `촬영 예정` ([3장](README.md#3-시연-영상)) |
| 2 | 마케팅 포트폴리오 | 웹 | 7 | [보기](Week02-Portfolio/SCREENSHOTS.md) | V2 `촬영 예정` ([3장](README.md#3-시연-영상)) |
| 3 | 손글씨 숫자 인식 | 데스크톱 + 웹 | 11 | [보기](Week03-DigitRecognition/SCREENSHOTS.md) | V3 · V4 `촬영 예정` ([3장](README.md#3-시연-영상)) |
| 4 | 할 일 관리 앱 My Tasks | 웹 | 8 | [보기](Week04-TodoApp/SCREENSHOTS.md) | V5 `촬영 예정` ([3장](README.md#3-시연-영상)) |
| 5·6 | 스마트 할 일 (자동 분류 · 데스크톱 레이아웃) | 웹 | 13 | [보기](Week05-06-SmartTodo/SCREENSHOTS.md) | V6 · V7 `촬영 예정` ([3장](README.md#3-시연-영상)) |
| 7·8 | 지식왕 도전 상식 퀴즈 | 웹 | 9 | [보기](Week07-08-QuizGame/SCREENSHOTS.md) | V8 · V9 `촬영 예정` ([3장](README.md#3-시연-영상)) |

---

## 1주차 · 나만의 시작 홈페이지

[화면 자세히 보기](Week01-StartPage/SCREENSHOTS.md) · [▶ 온라인으로 열기](https://racoon809.github.io/AI-Application-Practice/Week01-StartPage/)

| 라이트 | 다크 모드 |
|:---:|:---:|
| ![1주차 라이트](Week01-StartPage/screenshots/01_main_light.png) | ![1주차 다크](Week01-StartPage/screenshots/05_dark_mode.png) |

## 2주차 · 마케팅 포트폴리오

[화면 자세히 보기](Week02-Portfolio/SCREENSHOTS.md) · [▶ 온라인으로 열기](https://racoon809.github.io/AI-Application-Practice/Week02-Portfolio/)

| 첫 화면 (3초 목표) | 케이스 필터 |
|:---:|:---:|
| ![2주차 첫 화면](Week02-Portfolio/screenshots/01_hero.png) | ![2주차 필터](Week02-Portfolio/screenshots/04_case_filter_content.png) |

## 3주차 · 손글씨 숫자 인식

[화면 자세히 보기](Week03-DigitRecognition/SCREENSHOTS.md) · [▶ 웹 버전 온라인으로 열기](https://racoon809.github.io/AI-Application-Practice/Week03-DigitRecognition/web_version/)

| 데스크톱 (Tkinter) | 웹 (Canvas) |
|:---:|:---:|
| <img src="Week03-DigitRecognition/screenshots/desktop_03_digit3_result.png" alt="데스크톱 숫자 3" width="260"> | ![웹 숫자 3](Week03-DigitRecognition/screenshots/web_03_digit3_live.png) |
| `Predicted Digit: 3` · `Confidence: 99.98%` | 획마다 실시간 예측, 28×28 전처리 미리보기 |

## 4주차 · 할 일 관리 앱 My Tasks

[화면 자세히 보기](Week04-TodoApp/SCREENSHOTS.md) · [▶ 온라인으로 열기](https://racoon809.github.io/AI-Application-Practice/Week04-TodoApp/)

| 진행률 대시보드 | 새로고침 후 유지 |
|:---:|:---:|
| ![4주차 대시보드](Week04-TodoApp/screenshots/02_tasks_dashboard.png) | ![4주차 새로고침](Week04-TodoApp/screenshots/05_after_reload_persisted.png) |

## 5~6주차 · 스마트 할 일 관리

[화면 자세히 보기](Week05-06-SmartTodo/SCREENSHOTS.md) · [▶ 5주차](https://racoon809.github.io/AI-Application-Practice/Week05-06-SmartTodo/week05/) · [▶ 6주차](https://racoon809.github.io/AI-Application-Practice/Week05-06-SmartTodo/week06/)

| 5주차 · 자동 분류 확인 창 | 6주차 · 데스크톱 3단 레이아웃 |
|:---:|:---:|
| ![5주차 추천 창](Week05-06-SmartTodo/screenshots/w05_03_suggest_dialog.png) | ![6주차 1440px](Week05-06-SmartTodo/screenshots/w06_01_desktop_1440.png) |

## 7~8주차 · 지식왕 도전 상식 퀴즈

[화면 자세히 보기](Week07-08-QuizGame/SCREENSHOTS.md) · [▶ 온라인으로 열기](https://racoon809.github.io/AI-Application-Practice/Week07-08-QuizGame/)

| 7주차 · 정답 해설 | 8주차 · 스피드 퀴즈 | 결과와 TOP 10 |
|:---:|:---:|:---:|
| ![정답 피드백](Week07-08-QuizGame/screenshots/03_feedback_correct.png) | ![스피드 퀴즈](Week07-08-QuizGame/screenshots/05_speed_timer_hint.png) | ![결과](Week07-08-QuizGame/screenshots/07_result_ranking.png) |
