[전체 갤러리](../SCREENSHOTS.md) · [다음: 2주차 마케팅 포트폴리오 →](../Week02-Portfolio/SCREENSHOTS.md)

# 1주차 · 나만의 시작 홈페이지 실행 화면

시계, 구글 검색, 오늘의 할 일, 날씨, 기술 뉴스를 메모지 카드 2열로 배치한 개인 시작 페이지입니다.

| 항목 | 내용 |
|---|---|
| 분류 | 웹 앱 (단일 `index.html`) |
| 실행 | `index.html` 더블 클릭 · [GitHub Pages](https://racoon809.github.io/AI-Application-Practice/Week01-StartPage/) |
| 기술 | HTML, CSS, JavaScript, localStorage, Open-Meteo · Hacker News 공개 API |
| 자세한 설명 | [README.md](README.md) · [PRD.md](PRD.md) · [PROMPTS.md](PROMPTS.md) |
| 시연 영상 | V1 시작 페이지 한 바퀴 `촬영 예정` — [README 「시연 영상」](README.md#시연-영상)에서 장면·연결 방법 확인 |

> **촬영 조건** 2026-12-07, Playwright(Chromium) 1280×800. 시계는 2026-12-07 10:30(KST)으로 고정했습니다.
> 캡처 환경은 외부 인터넷이 막혀 있어 **날씨는 앱의 '예시 데이터', 뉴스는 '뉴스 사이트 바로가기'로 대체된 화면**입니다. 이 대체 화면도 앱이 직접 처리하는 기능입니다. GitHub Pages나 로컬에서 인터넷에 연결해 열면 실시간 값이 표시됩니다(`python tools/capture_screenshots.py w1 --online`으로 다시 캡처).

## 1. 메인 화면 (라이트)

시계·할 일·날씨·뉴스 카드가 2열로 배치됩니다.

![메인 화면](screenshots/01_main_light.png)

**확인 포인트** 카드 4개가 메모지 모양(핀, 기울기)으로 두 개씩 놓임 · 날짜·요일·시간대별 인사말 표시

## 2. 오늘의 할 일

할 일 2개를 추가하고 하나를 완료 체크한 상태입니다. 남은 개수와 전체 개수가 함께 바뀝니다.

![할 일 위젯](screenshots/02_todo_widget.png)

**확인 포인트** Enter로 추가 · 체크하면 취소선 · `✕` 삭제 · [완료 항목 지우기] · 새로고침해도 유지(`start.*` 키)

## 3. 지역별 날씨 (목포 선택)

지역 선택 상자에서 목포를 고른 화면입니다. 4일 예보가 함께 나옵니다.

![목포 날씨](screenshots/03_weather_mokpo.png)

**확인 포인트** 지역을 바꾸면 카드 제목 아래 지역명이 바뀜 · 연결이 막히면 빨간 점과 함께 '예시 데이터' 안내

## 4. 구글 검색바

검색어를 입력한 상태입니다. Enter 또는 [검색]을 누르면 `google.com/search?q=…`가 새 탭으로 열립니다.

![검색바](screenshots/04_search_bar.png)

## 5. 다크 모드

오른쪽 위 [다크 모드] 버튼을 누르면 카드 색이 어두운 톤으로 바뀝니다.

![다크 모드](screenshots/05_dark_mode.png)

## 6. 모바일 (390px)

좁은 화면에서는 카드가 1열로 정리됩니다.

<img src="screenshots/06_mobile.png" alt="모바일 화면" width="300">
