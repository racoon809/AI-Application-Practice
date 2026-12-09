[← 4주차 할 일 관리 앱](../Week04-TodoApp/SCREENSHOTS.md) · [전체 갤러리](../SCREENSHOTS.md) · [다음: 7~8주차 상식 퀴즈 →](../Week07-08-QuizGame/SCREENSHOTS.md)

# 5~6주차 · 스마트 할 일 관리 앱 실행 화면

5주차에 키워드 기반 자동 카테고리 분류를, 6주차에 데스크톱 3단 레이아웃을 더했습니다. 두 화면은 공통 로직 `core.js`를 함께 씁니다.

| 항목 | 내용 |
|---|---|
| 분류 | 웹 앱 (화면 2개 + 공통 `core.js`) |
| 실행 | [`week05/index.html`](week05/index.html) · [`week06/index.html`](week06/index.html) · GitHub Pages [5주차](https://racoon809.github.io/AI-Application-Practice/Week05-06-SmartTodo/week05/) / [6주차](https://racoon809.github.io/AI-Application-Practice/Week05-06-SmartTodo/week06/) |
| 기술 | HTML, CSS, JavaScript, `<dialog>`, localStorage, `node --test` |
| 자세한 설명 | [README.md](README.md) · [PRD.md](PRD.md) · [PROMPTS.md](PROMPTS.md) |
| 시연 영상 | V6 자동 카테고리 분류 `촬영 예정` · V7 반응형 레이아웃 `촬영 예정` — [README 「시연 영상」](README.md#시연-영상)에서 장면·연결 방법 확인 |

> **촬영 조건** 2026-12-07, Playwright(Chromium). 저장소를 비운 뒤 앱이 넣어 주는 예시 할 일 4개에서 시작했습니다. 5주차는 1280×800과 390px, 6주차는 1440 → 1100 → 400px로 창 폭을 바꿔 가며 찍었습니다.
> **네트워크** 캡처 환경은 외부 인터넷이 막혀 있었습니다. 이 주차는 서버 없이 브라우저 안에서만 동작하므로 기능 화면은 실제와 같고, 차이는 Google Fonts 대신 시스템 글꼴로 표시되는 점뿐입니다.

## 5주차 · 자동 카테고리 분류

### 1. 메인 화면

![5주차 메인](screenshots/w05_01_main.png)

### 2. 스마트 키워드 분석 (입력 중)

'개인'을 고른 채 「내일 회사 스케줄 확인」을 입력하면, 입력창 아래에 **업무 추천 (키워드: 회사, 스케줄)** 이 바로 나타납니다.

![스마트 힌트](screenshots/w05_02_smart_hint.png)

### 3. 자동 분류 확인 창

[추가]를 누르면 고른 카테고리(개인)와 추천(업무)이 달라 확인 창이 뜹니다. [업무(으)로 등록] 또는 [개인 그대로 등록]을 고릅니다.

![추천 확인 창](screenshots/w05_03_suggest_dialog.png)

### 4. 자동 재분류

「영화 보러 가기」를 업무로, 「중간고사 공부」를 개인으로 일부러 잘못 등록한 뒤 [🔄 자동 재분류]를 누른 화면입니다. 카테고리가 바뀔 항목만 골라 **현재 → 추천** 형태로 보여 주고, 체크한 것만 적용합니다.

![자동 재분류](screenshots/w05_04_reclassify_dialog.png)

### 5. 분류 설정

자동 분류 켜기/끄기, 「확인 후 적용」/「바로 적용」, 카테고리별 내 키워드 추가.

![분류 설정](screenshots/w05_05_settings_dialog.png)

### 6. 다크 모드

![5주차 다크 모드](screenshots/w05_06_dark_mode.png)

### 7. 모바일 (390px)

<img src="screenshots/w05_07_mobile.png" alt="5주차 모바일" width="300">

## 6주차 · 데스크톱 레이아웃

### 1. 1440px — 사이드바 | 목록 | 대시보드 3단

왼쪽 사이드바에 진행률 링·보기/카테고리 필터·분류·데이터 도구, 오른쪽에 카테고리별 진행률과 격언이 있습니다.

![6주차 1440px](screenshots/w06_01_desktop_1440.png)

### 2. 자동 분류 확인 창 (5주차 기능 그대로)

업무를 고른 채 「영화 보러 가기」를 추가하면 개인 추천 창이 뜹니다.

![6주차 추천 창](screenshots/w06_02_suggest_dialog.png)

### 3. 개인 필터 — 목록 제목이 「개인 할 일」로 바뀜

목록 제목 갱신은 `week06/ui.js`의 `renderFilterTitle` 훅이 담당합니다.

![개인 필터](screenshots/w06_03_filter_personal.png)

### 4. 1100px — 2단 (대시보드가 목록 아래로)

![1100px](screenshots/w06_04_tablet_1100.png)

### 5. 400px — 1단

<img src="screenshots/w06_05_mobile_400.png" alt="400px 1단" width="300">

### 6. 다크 모드

![6주차 다크 모드](screenshots/w06_06_dark_mode.png)

**확인 포인트** 창 폭 1440 → 1100 → 400px에서 3단 → 2단 → 1단 · 5주차 화면과 같은 저장 키(`todoApp.*`)를 써서 한쪽에서 추가한 할 일이 다른 쪽에도 보임

> 참고: 필터 버튼 옆 숫자는 **남은(미완료) 할 일 수**입니다. 그래서 할 일 4개 중 1개를 끝낸 상태에서 [전체] 옆에 3이 표시됩니다.
