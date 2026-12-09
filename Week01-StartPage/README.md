# 1주차 · 나만의 시작 홈페이지 (`Week01-StartPage`)

> 제출자 서승하 (243441) · 컴퓨터공학과 3학년 · GitHub [racoon809](https://github.com/racoon809) · 제출일 2026-10-28 · [전체 목차](../README.md)

**실행:** [`index.html`](index.html) 더블 클릭 (설치 불필요)

| 문서 | 내용 |
|---|---|
| [PRD.md](PRD.md) | 요구사항 (사후 정리) |
| [PROMPTS.md](PROMPTS.md) | 사용한 프롬프트 6개 |
| [SCREENSHOTS.md](SCREENSHOTS.md) | 실행 화면 6장과 확인 포인트 |
| [CLAUDE.md](CLAUDE.md) | 이 폴더 작업 규칙 |

**실습 화면과 시연 영상**

| 대표 실습 화면 | 시연 영상 |
|:---:|:---|
| <img src="screenshots/01_main_light.png" alt="시작 페이지 한 바퀴" width="280"> | **V1 · 시작 페이지 한 바퀴** — `촬영 예정`<br>장면: 할 일 추가 → 지역 목포로 변경 → 검색 → 다크 모드<br>저장 경로: `Week01-StartPage/media/demo.mp4` (15~30초, .mp4 H.264, 10MB 이하) |

클로드 아티팩트에서 자연어 프롬프트만으로 만든 개인 시작 페이지입니다. HTML·CSS·JS가 `index.html` 한 파일에 들어 있습니다.

## 교수님 실행 가이드 (단계별)

**사전 요구사항** 웹 브라우저(Chrome·Edge 권장)만 있으면 됩니다. 실시간 날씨·뉴스를 보려면 인터넷 연결이 필요합니다.
**진입점** [`index.html`](index.html) · [GitHub Pages](https://racoon809.github.io/AI-Application-Practice/Week01-StartPage/)

1. `index.html`을 더블 클릭합니다. 시계·할 일·날씨·뉴스 카드 4개가 두 개씩 놓이면 정상입니다.
2. 「오늘의 할 일」에 할 일을 적고 Enter → 체크 → `F5`로 새로고침해도 남아 있는지 봅니다.
3. 날씨 카드의 지역을 **목포**로 바꿉니다. 인터넷이 막혀 있으면 '예시 데이터' 안내가 나옵니다.
4. 검색바에 검색어를 넣고 Enter → 구글 검색 결과가 새 탭으로 열립니다.
5. 오른쪽 위 **[다크 모드]**를 누르고, 창 폭을 줄여 카드가 1열이 되는지 봅니다.

| 1. 메인 | 2. 할 일 | 3. 목포 날씨 |
|:---:|:---:|:---:|
| ![메인](screenshots/01_main_light.png) | ![할 일](screenshots/02_todo_widget.png) | ![날씨](screenshots/03_weather_mokpo.png) |
| **4. 검색** | **5. 다크 모드** | **5. 모바일 1열** |
| ![검색](screenshots/04_search_bar.png) | ![다크](screenshots/05_dark_mode.png) | <img src="screenshots/06_mobile.png" alt="모바일" width="150"> |

> 스크린샷은 외부 인터넷이 막힌 환경에서 찍어 날씨·뉴스가 **오프라인 대체 화면**으로 나옵니다. 자세한 촬영 조건은 [SCREENSHOTS.md](SCREENSHOTS.md)에 있습니다.

## 기능
| 위젯 | 구현 |
|---|---|
| 현재 시간 | 1초마다 갱신되는 디지털 시계, 한국어 날짜·요일, 시간대별 인사 |
| 구글 검색바 | 입력어로 `google.com/search?q=` 새 탭 열기 |
| 오늘의 날씨 | Open-Meteo 공개 API(키 불필요), 서울·목포·부산·광주·제주 선택, 4일 예보 |
| 최신 기술 뉴스 | Hacker News 공개 API 인기 글 6개 (15분마다 갱신) |
| 오늘의 할 일 | 추가·완료·삭제, 브라우저 localStorage 저장 |
| 공통 | 메모지 2열 배치(모바일 1열), 다크 모드, 외부 연결이 막히면 예시 데이터/뉴스 사이트 바로가기로 대체 |

## 사용한 프롬프트 (강의 순서)
아이디어 전달 → 스타일·기능 보완 → 구현 시작 → 구글 스타일 → 할 일 추가 → 메모지 2열 배치, 6개 프롬프트의 원문과 결과는 **[PROMPTS.md](PROMPTS.md)**에 있습니다.

## 웹 게시 방법
### A. 클로드 아티팩트로 게시 (강의 방식)
1. claude.ai 왼쪽 사이드바 **[아티팩트] → [+ 새 아티팩트] → [앱 및 웹사이트]**
2. 위 프롬프트로 제작하거나, 이 `index.html` 내용을 붙여 넣고 "이 코드로 아티팩트를 만들어 줘" 요청
3. 아티팩트 상단 **[게시] → [게시 및 링크 복사] → [링크 복사]**
4. 복사한 링크를 브라우저 주소창에 붙여 넣어 확인
> 아티팩트 환경은 외부 API 요청을 막을 수 있습니다. 이때 날씨는 '예시 데이터'로, 뉴스는 실제 뉴스 사이트 바로가기로 표시됩니다.

### B. GitHub Pages로 게시 (실시간 날씨·뉴스 동작)
1. 저장소 **Settings → Pages → Branch: `main` / `/(root)` → Save**
2. 1~2분 뒤 https://racoon809.github.io/AI-Application-Practice/Week01-StartPage/ 접속 (루트의 `.nojekyll` 파일 덕분에 파일이 그대로 게시됨)

## 게시 링크
| 구분 | 링크 |
|---|---|
| Claude 아티팩트 | https://claude.ai/artifact/4evmxAcH7cLU5dCWqq8QWw |
| GitHub Pages | https://racoon809.github.io/AI-Application-Practice/Week01-StartPage/ |

> 아티팩트는 처음에 비공개입니다. **[공유]** 메뉴에서 링크가 있는 모든 사용자가 볼 수 있게 바꾼 뒤, 로그아웃한 창(시크릿 창)에서 열리는지 확인하세요.

## 시연 영상

| ID | 영상 | 보여 줄 장면 (15~30초) | 같이 볼 스크린샷 | 상태 | 연결 방식 | 영상 링크 | 파일로 넣을 때 |
|---|---|---|---|---|---|---|---|
| V1 | 시작 페이지 한 바퀴 | 할 일 추가 → 지역 목포로 변경 → 검색 → 다크 모드 | [01_main_light](screenshots/01_main_light.png) · [03_weather_mokpo](screenshots/03_weather_mokpo.png) · [05_dark_mode](screenshots/05_dark_mode.png) | `촬영 예정` | (업로드 후 선택) | (업로드 후 입력) | `media/demo.mp4` |

영상 넣는 절차와 연결 방식은 루트 README [3장 시연 영상](../README.md#3-시연-영상)과 같습니다. GitHub 업로드 방식은 이 파일 편집 화면에 `.mp4`(H.264, 10MB 이하 권장)를 끌어다 놓아 생기는 `https://github.com/user-attachments/assets/...` 주소를 **이 줄 아래에 한 줄로** 두면 README 안에서 바로 재생됩니다. 그다음 위 표의 상태를 `완료`로 바꾸고, 맨 위 「실습 화면과 시연 영상」 표와 루트 README 3장도 같이 고칩니다.

## 제출·수정 이력

| 구분 | 내용 |
|---|---|
| 흐름 | **1주차(이 폴더)** → [2주차 포트폴리오](../Week02-Portfolio/) |
| 최초 제출 (2026-10-28) | claude.ai 아티팩트 + 저장소 `index.html` |
| 추가 실습 | 없음 (단독 실습) |
| 2026-12-07 수정 | 없음 (코드 변경 없음) |
| 2026-12-07 추가 | [PRD.md](PRD.md)(사후 정리), [PROMPTS.md](PROMPTS.md), [CLAUDE.md](CLAUDE.md), 스크린샷 6장, 이 실행 가이드 |
