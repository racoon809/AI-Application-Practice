# AI-Application-Practice · 인공지능활용실습 1~8주차

국립목포대학교 「인공지능활용실습」 과목에서 Claude(claude.ai)와 Claude Code로 진행한 바이브 코딩 실습 결과물입니다.
1주차 시작 페이지부터 7·8주차 퀴즈 게임까지 **어떻게 발전했는지, 어떻게 실행하는지, 실행하면 어떤 화면이 나오는지**를 이 문서 하나로 따라갈 수 있게 정리했습니다. 각 주차 폴더는 독립적으로 실행됩니다.

> **설치 없이 바로 보기** → [1~8주차 목록 페이지](https://racoon809.github.io/AI-Application-Practice/) · [주차별 웹 배포 주소](#웹-배포-주소-github-pages) · [실행 화면 갤러리 (SCREENSHOTS.md)](SCREENSHOTS.md)
> **직접 실행해 보기** → [교수님용 단계별 실행 가이드](#2-교수님용-실행-가이드)
> 주차마다 `README.md`(실행) · `PRD.md`(기획) · `PROMPTS.md`(프롬프트) · `SCREENSHOTS.md`(화면) · `CLAUDE.md`(작업 규칙)를 같은 형식으로 갖췄습니다.

**교수님께 — 이 문서를 읽는 순서**

| 순서 | 볼 곳 | 알 수 있는 것 |
|:---:|---|---|
| ① | [1장 한눈에 보기](#한눈에-보기) · [초기 실습에서 최종 과제까지](#초기-실습에서-최종-과제까지) | 1~8주차에 무엇을 만들었고, 실습이 최종 과제로 어떻게 이어졌는지 |
| ② | [2장 실행 순서 4단계](#실행-순서-4단계) | 환경 설정 → 저장소 준비 → 실행 진입점·명령어 → 단계별 실행과정 |
| ③ | [단계별 실행 결과 확인표](#단계별-실행-결과-확인표) | 주차마다 무엇을 조작하면 어떤 결과가 나와야 정상인지, 대응 스크린샷 |
| ④ | 2장 1~8단계의 스크린샷 표 | 실제 실행 화면 54장으로 결과 비교 |

> **지금 바로 볼 수 있는 것은 실행 화면 스크린샷 54장입니다.** 시연 영상 V1~V9는 2026-12-08 기준 **0 / 9 (모두 촬영 예정)** 이며, 촬영·업로드 후 [3장](#3-시연-영상)의 V1~V9 규칙에 따라 각 단계의 「시연 영상」 칸에 연결됩니다. 영상이 없어도 각 단계의 스크린샷과 「따라 해 보기」만으로 모든 기능을 확인할 수 있습니다.

## 제출자 정보

| 항목 | 내용 |
|---|---|
| 이름 | 서승하 |
| 학번 | 243441 |
| 학과 / 학년 | 컴퓨터공학과 / 3학년 |
| GitHub 아이디 | [racoon809](https://github.com/racoon809) |
| 저장소 주소 | https://github.com/racoon809/AI-Application-Practice |
| 웹 배포 주소 | https://racoon809.github.io/AI-Application-Practice/ (1~8주차 목록 페이지, [주차별 주소](#웹-배포-주소-github-pages)) |
| 제출일 | 2026-10-28 |
| 문서·스크린샷 보완 | 2026-12-07 (실행 가이드, 스크린샷 54장, 테스트 6개 추가, 2주차 버그 수정) · 2026-12-08 (시연 영상 자리, 루트 목록 페이지, 주차별 연결 지도, 영상 일관성 검사 도구, 교수님용 읽는 순서·실행 순서 4단계·환경 설정 명령어·실행 결과 확인표) |

## 목차
1. [1~8주차 한눈에 보기](#1-18주차-한눈에-보기)
   - [한눈에 보기 (실습 8개)](#한눈에-보기) · [웹 배포 주소](#웹-배포-주소-github-pages) · [배포 준비 현황](#배포-준비-현황-2026-12-08) · [주차별 연결 지도](#주차별-연결-지도-웹-주소--실행화면--시연-영상) · [초기 실습에서 최종 과제까지](#초기-실습에서-최종-과제까지) · [발전 흐름](#발전-흐름) · [주차별 제출·수정·추가 실습 이력](#주차별-제출수정추가-실습-이력)
2. [교수님용 실행 가이드](#2-교수님용-실행-가이드)
   - [실행 순서 4단계](#실행-순서-4단계) · [사전 요구사항](#사전-요구사항) · [환경 설정 명령어](#환경-설정-명령어-windows-기준) · [저장소 받기](#0단계--저장소-받기) · [실행 진입점](#실행-진입점-한눈에-보기) · [실행 결과 확인표](#단계별-실행-결과-확인표)
   - [1단계 · 1주차](#1단계--1주차-나만의-시작-홈페이지) · [2단계 · 2주차](#2단계--2주차-마케팅-포트폴리오) · [3단계 · 3주차](#3단계--3주차-손글씨-숫자-인식) · [4단계 · 4주차](#4단계--4주차-할-일-관리-앱-my-tasks) · [5단계 · 5주차](#5단계--5주차-자동-카테고리-분류) · [6단계 · 6주차](#6단계--6주차-데스크톱-레이아웃) · [7단계 · 7주차](#7단계--7주차-상식-퀴즈와-할루시네이션-방지) · [8단계 · 8주차](#8단계--8주차-게임-확장과-커스텀-명령어) · [마무리](#마무리--테스트-실행과-데이터-초기화)
3. [시연 영상](#3-시연-영상)
   - [V1~V9 현황](#v1v9-현황) · [영상 넣는 절차](#영상-넣는-절차) · [완료로 바꿀 때 고칠 7곳](#완료로-바꿀-때-함께-고칠-7곳)
4. [검증 결과](#4-검증-결과)
5. [캡처 환경과 문서 출처 안내](#5-캡처-환경과-문서-출처-안내)
6. [문서 체계와 폴더 구조](#6-문서-체계와-폴더-구조)
7. [데이터 저장 방식 (채점 가이드)](#7-데이터-저장-방식-채점-가이드)
8. [GitHub Pages 배포와 유의 사항](#8-github-pages-배포와-유의-사항)
9. [최종 제출 체크리스트](#9-최종-제출-체크리스트)
   - [A. 제출 전 확인](#a-제출-전-확인-제출자) · [B. 5분 확인 경로](#b-5분-확인-경로-채점자) · [C. 3주차 데스크톱 GUI](#c-3주차-데스크톱-gui-실행-windows) · [D. 테스트 결과](#d-테스트-결과) · [E. 전처리를 두 번 구현한 이유](#e-데스크톱numpy과-웹javascript-전처리를-함께-두는-이유) · [F. 남은 수동 확인 사항](#f-남은-수동-확인-사항)
10. [스크린샷 다시 찍기와 문서 점검](#10-스크린샷-다시-찍기와-문서-점검) · [사용 도구](#사용-도구)
11. [1~8주차 회고](#11-18주차-회고) — 요약 · [회고 전문 (docs/retrospective-week01-08.md)](docs/retrospective-week01-08.md)

---

## 1. 1~8주차 한눈에 보기

### 한눈에 보기

1주차부터 8주차까지 **실습 8개를 한 행씩** 정리했습니다. 저장소 폴더는 하나의 앱을 두 주에 걸쳐 확장한 실습을 함께 담기 때문에 `Week05-06-SmartTodo`(5주차 `week05/`, 6주차 `week06/`)와 `Week07-08-QuizGame`(7주차 게임, 8주차 게임 모드 확장 + `.claude/commands/`)으로 묶여 있지만, 아래 표에서는 주차마다 따로 보이게 나눴습니다.

| 주차 | 실습 주제 · 핵심 기능 | 로컬 실행 (진입점) | 웹 배포 주소 (GitHub Pages) | 대표 실행화면 | 상세 문서 |
|:---:|---|---|---|:---:|---|
| **1** | **나만의 시작 홈페이지**<br>시계 · 구글 검색 · 날씨(Open-Meteo) · 기술 뉴스 · 오늘의 할 일 · 다크 모드 | `Week01-StartPage/index.html` 더블 클릭 | [▶ …/Week01-StartPage/](https://racoon809.github.io/AI-Application-Practice/Week01-StartPage/) | [아래 1번](#대표-실행화면-8개) | [단계별 안내](#1단계--1주차-나만의-시작-홈페이지)<br>[README](Week01-StartPage/README.md) · [실행 화면](Week01-StartPage/SCREENSHOTS.md)<br>[PRD](Week01-StartPage/PRD.md) · [프롬프트](Week01-StartPage/PROMPTS.md) |
| **2** | **마케팅 포트폴리오**<br>PRD(5W1H) 9개 섹션 · Before/After 차트 · 케이스 필터 · 문의 폼 검증 | `Week02-Portfolio/index.html` 더블 클릭 | [▶ …/Week02-Portfolio/](https://racoon809.github.io/AI-Application-Practice/Week02-Portfolio/) | [아래 2번](#대표-실행화면-8개) | [단계별 안내](#2단계--2주차-마케팅-포트폴리오)<br>[README](Week02-Portfolio/README.md) · [실행 화면](Week02-Portfolio/SCREENSHOTS.md)<br>[PRD](Week02-Portfolio/PRD.md) · [프롬프트](Week02-Portfolio/PROMPTS.md) |
| **3** | **손글씨 숫자 인식**<br>MNIST 신경망 784→128→10 · 획마다 실시간 예측 · 웹·데스크톱 두 버전 | 웹: `Week03-DigitRecognition/web_version/index.html`<br>데스크톱: `desktop_version/` 의 `run_digit_recognition.bat` (Python 3.10+) | 웹: [▶ …/Week03-DigitRecognition/web_version/](https://racoon809.github.io/AI-Application-Practice/Week03-DigitRecognition/web_version/)<br>데스크톱: Pages 불가 → 로컬 실행 | [아래 3번](#대표-실행화면-8개) | [단계별 안내](#3단계--3주차-손글씨-숫자-인식)<br>[README](Week03-DigitRecognition/README.md) · [실행 화면](Week03-DigitRecognition/SCREENSHOTS.md)<br>[PRD](Week03-DigitRecognition/PRD.md) · [프롬프트](Week03-DigitRecognition/PROMPTS.md) |
| **4** | **할 일 관리 앱 My Tasks**<br>카테고리·우선순위 · 진행률 대시보드 · 새로고침 후 유지 · JSON 백업 | `Week04-TodoApp/index.html` 더블 클릭 | [▶ …/Week04-TodoApp/](https://racoon809.github.io/AI-Application-Practice/Week04-TodoApp/) | [아래 4번](#대표-실행화면-8개) | [단계별 안내](#4단계--4주차-할-일-관리-앱-my-tasks)<br>[README](Week04-TodoApp/README.md) · [실행 화면](Week04-TodoApp/SCREENSHOTS.md)<br>[PRD](Week04-TodoApp/PRD.md) · [프롬프트](Week04-TodoApp/PROMPTS.md) |
| **5** | **자동 카테고리 분류**<br>키워드 점수 추천 · 추천 확인 창 · 자동 재분류 · 분류 설정 | `Week05-06-SmartTodo/week05/index.html` 더블 클릭 | [▶ …/Week05-06-SmartTodo/week05/](https://racoon809.github.io/AI-Application-Practice/Week05-06-SmartTodo/week05/) | [아래 5번](#대표-실행화면-8개) | [단계별 안내](#5단계--5주차-자동-카테고리-분류)<br>[README](Week05-06-SmartTodo/README.md) · [실행 화면](Week05-06-SmartTodo/SCREENSHOTS.md)<br>[PRD](Week05-06-SmartTodo/PRD.md) · [프롬프트](Week05-06-SmartTodo/PROMPTS.md) |
| **6** | **데스크톱 레이아웃**<br>사이드바 \| 목록 \| 대시보드 3단 · 폭에 따라 2단·1단 · 5주차와 데이터 공유 | `Week05-06-SmartTodo/week06/index.html` 더블 클릭 (1280px 이상) | [▶ …/Week05-06-SmartTodo/week06/](https://racoon809.github.io/AI-Application-Practice/Week05-06-SmartTodo/week06/) | [아래 6번](#대표-실행화면-8개) | [단계별 안내](#6단계--6주차-데스크톱-레이아웃)<br>[README](Week05-06-SmartTodo/README.md) · [실행 화면](Week05-06-SmartTodo/SCREENSHOTS.md)<br>[PRD](Week05-06-SmartTodo/PRD.md) · [프롬프트](Week05-06-SmartTodo/PROMPTS.md) |
| **7** | **상식 퀴즈 + 검증 가이드라인**<br>4개 분야 40문제 · 즉시 해설 · TOP 10 · 할루시네이션 교차 검증 | `Week07-08-QuizGame/index.html` 더블 클릭 → **클래식** | [▶ …/Week07-08-QuizGame/](https://racoon809.github.io/AI-Application-Practice/Week07-08-QuizGame/) | [아래 7번](#대표-실행화면-8개) | [단계별 안내](#7단계--7주차-상식-퀴즈와-할루시네이션-방지)<br>[README](Week07-08-QuizGame/README.md) · [실행 화면](Week07-08-QuizGame/SCREENSHOTS.md)<br>[PRD](Week07-08-QuizGame/PRD.md) · [프롬프트](Week07-08-QuizGame/PROMPTS.md) |
| **8** | **게임 확장 + 커스텀 명령어**<br>스피드(15초·힌트 -5점)·카테고리 모드 · `/quiz-validate` · `/quiz-range` · `/quiz-add` | 게임: 7주차와 같은 `index.html` → **스피드 퀴즈 / 카테고리 도전**<br>명령어: `cd Week07-08-QuizGame` → `claude` → `/quiz-validate` | 게임: [▶ …/Week07-08-QuizGame/](https://racoon809.github.io/AI-Application-Practice/Week07-08-QuizGame/) (모드 선택)<br>명령어: Pages 불가 → Claude Code(CLI) | [아래 8번](#대표-실행화면-8개) | [단계별 안내](#8단계--8주차-게임-확장과-커스텀-명령어)<br>[README](Week07-08-QuizGame/README.md) · [실행 화면](Week07-08-QuizGame/SCREENSHOTS.md)<br>[PRD](Week07-08-QuizGame/PRD.md) · [프롬프트](Week07-08-QuizGame/PROMPTS.md)<br>[명령어 파일](Week07-08-QuizGame/.claude/commands/) |

#### 대표 실행화면 (8개)

이미지를 누르면 그 주차의 실행 화면 전체(SCREENSHOTS.md)로 이동합니다.

| **1주차 · 시작 홈페이지** | **2주차 · 포트폴리오** | **3주차 · 숫자 인식 (웹)** | **4주차 · 할 일 관리** |
|:---:|:---:|:---:|:---:|
| [![1주차 · 시작 홈페이지](Week01-StartPage/screenshots/01_main_light.png)](Week01-StartPage/SCREENSHOTS.md) | [![2주차 · 포트폴리오](Week02-Portfolio/screenshots/01_hero.png)](Week02-Portfolio/SCREENSHOTS.md) | [![3주차 · 숫자 인식 (웹)](Week03-DigitRecognition/screenshots/web_03_digit3_live.png)](Week03-DigitRecognition/SCREENSHOTS.md) | [![4주차 · 할 일 관리](Week04-TodoApp/screenshots/02_tasks_dashboard.png)](Week04-TodoApp/SCREENSHOTS.md) |
| **5주차 · 자동 분류** | **6주차 · 데스크톱 3단** | **7주차 · 퀴즈 해설** | **8주차 · 스피드 퀴즈** |
| [![5주차 · 자동 분류](Week05-06-SmartTodo/screenshots/w05_03_suggest_dialog.png)](Week05-06-SmartTodo/SCREENSHOTS.md) | [![6주차 · 데스크톱 3단](Week05-06-SmartTodo/screenshots/w06_01_desktop_1440.png)](Week05-06-SmartTodo/SCREENSHOTS.md) | [![7주차 · 퀴즈 해설](Week07-08-QuizGame/screenshots/03_feedback_correct.png)](Week07-08-QuizGame/SCREENSHOTS.md) | [![8주차 · 스피드 퀴즈](Week07-08-QuizGame/screenshots/05_speed_timer_hint.png)](Week07-08-QuizGame/SCREENSHOTS.md) |

- 웹 앱은 설치·빌드·서버 없이 `index.html`을 더블 클릭하면 실행됩니다 (Chrome·Edge 권장). Python은 3주차 데스크톱 버전에만 필요합니다.
- 각 주차의 나머지 실행 화면(총 **54장**)은 [2장](#2-교수님용-실행-가이드)의 단계별 안내와 [실행 화면 갤러리(SCREENSHOTS.md)](SCREENSHOTS.md)에 모두 연결되어 있습니다.

각 주차의 대표 화면과 시연 영상(V1~V9)은 [2장](#2-교수님용-실행-가이드)의 단계마다 나란히 놓았고, 영상 현황은 [3장](#3-시연-영상)에 있습니다. (2026-12-08 기준 9개 모두 `촬영 예정`, 주차별 정리는 [연결 지도](#주차별-연결-지도-웹-주소--실행화면--시연-영상))

### 웹 배포 주소 (GitHub Pages)

GitHub에 푸시하고 **Settings → Pages**에서 `main` / `/(root)`를 켜면 1~2분 뒤 아래 주소로 바로 열립니다. ([8장](#8-github-pages-배포와-유의-사항))

| 구분 | 주소 | 비고 |
|---|---|---|
| 전체 목록 (루트) | [https://racoon809.github.io/AI-Application-Practice/](https://racoon809.github.io/AI-Application-Practice/) | 1~8주차 카드 목록 페이지 (루트 [`index.html`](index.html)) |
| 1주차 | [https://racoon809.github.io/AI-Application-Practice/Week01-StartPage/](https://racoon809.github.io/AI-Application-Practice/Week01-StartPage/) | 인터넷이 되면 실시간 날씨·뉴스 |
| 2주차 | [https://racoon809.github.io/AI-Application-Practice/Week02-Portfolio/](https://racoon809.github.io/AI-Application-Practice/Week02-Portfolio/) | |
| 3주차 (웹) | [https://racoon809.github.io/AI-Application-Practice/Week03-DigitRecognition/web_version/](https://racoon809.github.io/AI-Application-Practice/Week03-DigitRecognition/web_version/) | `model.js` 가중치로 브라우저에서 예측 |
| 3주차 (데스크톱) | — | Python·Tkinter 프로그램이라 Pages 불가 → [3-B 로컬 실행](#3-b-데스크톱-버전-python-필요-tkinter--numpy) |
| 4주차 | [https://racoon809.github.io/AI-Application-Practice/Week04-TodoApp/](https://racoon809.github.io/AI-Application-Practice/Week04-TodoApp/) | |
| 5주차 | [https://racoon809.github.io/AI-Application-Practice/Week05-06-SmartTodo/week05/](https://racoon809.github.io/AI-Application-Practice/Week05-06-SmartTodo/week05/) | 6주차와 같은 데이터 공유 |
| 6주차 | [https://racoon809.github.io/AI-Application-Practice/Week05-06-SmartTodo/week06/](https://racoon809.github.io/AI-Application-Practice/Week05-06-SmartTodo/week06/) | 1280px 이상 창 권장 |
| 7주차 | [https://racoon809.github.io/AI-Application-Practice/Week07-08-QuizGame/](https://racoon809.github.io/AI-Application-Practice/Week07-08-QuizGame/) | 클래식 모드 |
| 8주차 (게임) | [https://racoon809.github.io/AI-Application-Practice/Week07-08-QuizGame/](https://racoon809.github.io/AI-Application-Practice/Week07-08-QuizGame/) | 7주차와 같은 주소에서 스피드 퀴즈 / 카테고리 도전 모드 선택 |
| 8주차 (명령어) | — | Claude Code(CLI) 전용 → [8단계 안내](#8단계--8주차-게임-확장과-커스텀-명령어) |

> Claude 아티팩트 주소(1주차 https://claude.ai/artifact/4evmxAcH7cLU5dCWqq8QWw · 2주차 https://claude.ai/artifact/Lkdq7n5qtsNyY6HBGiTiC1)는 공개로 바꿔야 채점자가 열 수 있습니다. ([F-1](#f-남은-수동-확인-사항))

### 배포 준비 현황 (2026-12-08)

| 항목 | 상태 | 확인 방법 |
|---|:---:|---|
| 실행화면 스크린샷 | **54장 준비 완료** (1~8주차 전부) | [SCREENSHOTS.md](SCREENSHOTS.md) · 이 README에 54장 모두 연결 |
| 웹 배포 주소 (GitHub Pages) | **주소 준비 완료** — 푸시 후 Pages를 켜면 열림 | [웹 배포 주소](#웹-배포-주소-github-pages) 표 |
| 루트 목록 페이지 `index.html` | **포함** | 루트 주소가 404 대신 1~8주차 카드 목록을 보여 줌 |
| `.nojekyll` | **포함** | Jekyll 변환을 건너뛰어 `.claude` 등 파일을 그대로 게시 ([8장 3)](#3-nojekyll과-루트-indexhtml-둘-다-이-저장소에-포함됨)) |
| 시연 영상 V1~V9 | **0 / 9 완료 (9개 모두 `촬영 예정`)** | 저장소에 `media/` 폴더·영상 파일·영상 링크 없음. 자리와 경로는 모두 준비됨 ([3장](#3-시연-영상)) |
| 1·2주차 Claude 아티팩트 공개 | 제출자 확인 필요 | [F-1](#f-남은-수동-확인-사항) |

### 주차별 연결 지도 (웹 주소 · 실행화면 · 시연 영상)

한 주차를 볼 때 필요한 것을 한 줄에 모았습니다. **웹 주소로 직접 열어 보고 → 대표 화면과 전체 스크린샷으로 정상 화면을 비교하고 → 시연 영상으로 움직임을 확인**하는 순서입니다.

| 주차 | 웹 배포 주소 | 대표 실행화면 | 전체 스크린샷 | 시연 영상 | 영상 저장 경로 |
|:---:|---|---|---|---|---|
| 1 | [열기](https://racoon809.github.io/AI-Application-Practice/Week01-StartPage/) | [01_main_light](Week01-StartPage/screenshots/01_main_light.png) | [6장](Week01-StartPage/SCREENSHOTS.md) | [V1](#1단계--1주차-나만의-시작-홈페이지) `촬영 예정` | `Week01-StartPage/media/demo.mp4` |
| 2 | [열기](https://racoon809.github.io/AI-Application-Practice/Week02-Portfolio/) | [01_hero](Week02-Portfolio/screenshots/01_hero.png) | [7장](Week02-Portfolio/SCREENSHOTS.md) | [V2](#2단계--2주차-마케팅-포트폴리오) `촬영 예정` | `Week02-Portfolio/media/demo.mp4` |
| 3 (웹) | [열기](https://racoon809.github.io/AI-Application-Practice/Week03-DigitRecognition/web_version/) | [web_03_digit3_live](Week03-DigitRecognition/screenshots/web_03_digit3_live.png) | [11장 중 웹 5장](Week03-DigitRecognition/SCREENSHOTS.md) | [V3](#3-a-웹-버전-설치-없음-먼저-권장) `촬영 예정` | `Week03-DigitRecognition/media/demo-web.mp4` |
| 3 (데스크톱) | — 로컬 실행 (Python) | [desktop_03_digit3_result](Week03-DigitRecognition/screenshots/desktop_03_digit3_result.png) | [11장 중 데스크톱 6장](Week03-DigitRecognition/SCREENSHOTS.md) | [V4](#3-b-데스크톱-버전-python-필요-tkinter--numpy) `촬영 예정` | `Week03-DigitRecognition/media/demo-desktop.mp4` |
| 4 | [열기](https://racoon809.github.io/AI-Application-Practice/Week04-TodoApp/) | [02_tasks_dashboard](Week04-TodoApp/screenshots/02_tasks_dashboard.png) | [8장](Week04-TodoApp/SCREENSHOTS.md) | [V5](#4단계--4주차-할-일-관리-앱-my-tasks) `촬영 예정` | `Week04-TodoApp/media/demo.mp4` |
| 5 | [열기](https://racoon809.github.io/AI-Application-Practice/Week05-06-SmartTodo/week05/) | [w05_03_suggest_dialog](Week05-06-SmartTodo/screenshots/w05_03_suggest_dialog.png) | [13장 중 5주차 7장](Week05-06-SmartTodo/SCREENSHOTS.md) | [V6](#5단계--5주차-자동-카테고리-분류) `촬영 예정` | `Week05-06-SmartTodo/media/demo-week05.mp4` |
| 6 | [열기](https://racoon809.github.io/AI-Application-Practice/Week05-06-SmartTodo/week06/) | [w06_01_desktop_1440](Week05-06-SmartTodo/screenshots/w06_01_desktop_1440.png) | [13장 중 6주차 6장](Week05-06-SmartTodo/SCREENSHOTS.md) | [V7](#6단계--6주차-데스크톱-레이아웃) `촬영 예정` | `Week05-06-SmartTodo/media/demo-week06.mp4` |
| 7 | [열기](https://racoon809.github.io/AI-Application-Practice/Week07-08-QuizGame/) (클래식) | [03_feedback_correct](Week07-08-QuizGame/screenshots/03_feedback_correct.png) | [9장 중 7주차 4장](Week07-08-QuizGame/SCREENSHOTS.md) | [V8](#7단계--7주차-상식-퀴즈와-할루시네이션-방지) `촬영 예정` | `Week07-08-QuizGame/media/demo-quiz.mp4` |
| 8 | [열기](https://racoon809.github.io/AI-Application-Practice/Week07-08-QuizGame/) (스피드·카테고리) · 명령어는 CLI | [05_speed_timer_hint](Week07-08-QuizGame/screenshots/05_speed_timer_hint.png) | [9장 중 8주차 5장](Week07-08-QuizGame/SCREENSHOTS.md) | [V9](#8단계--8주차-게임-확장과-커스텀-명령어) `촬영 예정` | `Week07-08-QuizGame/media/demo-commands.mp4` |

스크린샷 합계: 6 + 7 + 11 + 8 + 7 + 6 + 4 + 5 = **54장**. 시연 영상 상태는 이 표를 포함해 7곳에 같은 값으로 적혀 있으며, `python tools/check_videos.py`로 서로 어긋나지 않는지 검사합니다 ([3장](#완료로-바꿀-때-함께-고칠-7곳)).

### 초기 실습에서 최종 과제까지

8주 동안 만든 결과물은 따로 떨어진 과제가 아니라, **같은 작업 방식을 한 단계씩 넓혀 간 하나의 흐름**입니다.

1. **1주차 — 프롬프트만으로 만든 첫 결과물.** claude.ai에서 자연어로 요청해 시계·검색·날씨·뉴스·할 일이 있는 시작 페이지를 만들고, "요청 → 확인 → 수정"을 반복하는 기본 사이클을 익혔습니다.
2. **2주차 — 기획(PRD)부터 시작.** 5W1H로 PRD를 먼저 쓰고 뼈대 → 기능 → 디자인 → 점검 4단계로 나눠 요청했습니다. 이후 모든 주차가 이 "PRD → 단계별 요청" 방식을 따릅니다.
3. **3주차 — Claude Code와 테스트 도입.** 터미널의 Claude Code로 손글씨 숫자 인식 프로그램을 데스크톱(Python)·웹(JavaScript) 두 버전으로 만들고, 두 버전이 같은 입력을 만드는지 자동 테스트로 확인했습니다. `CLAUDE.md`로 작업 규칙을 남기기 시작했습니다.
4. **4~6주차 — 한 앱을 세 주에 걸쳐 키우기.** 4주차에 PRD를 5단계 프롬프트로 나눠 할 일 앱을 만들고(제출 원본 보존), 5주차에 키워드 점수 기반 **자동 카테고리 분류**를, 6주차에 화면 캡처를 입력으로 **데스크톱 3단 레이아웃**을 더했습니다. 5·6주차는 공통 로직 `core.js` 하나를 함께 쓰고 자동 테스트 9개로 지킵니다.
5. **7~8주차 — 최종 과제: 검증과 자동화.** 7주차에는 AI가 만든 퀴즈 40문제의 사실 오류(할루시네이션)를 막기 위해 교차 검증 가이드라인을 `CLAUDE.md`에 저장하고 전체 문제를 다시 점검했습니다. 8주차에는 같은 게임에 스피드·카테고리 모드를 더하고, 반복 작업인 검증·분석·문제 추가를 **커스텀 명령어 3개**(`/quiz-validate` · `/quiz-range` · `/quiz-add`)로 자동화했습니다.

정리하면 **프롬프트(1) → 기획(2) → 코드·테스트(3) → 단계별 확장(4~6) → 검증 규칙과 자동화(7~8)** 순서로, 결과물의 크기보다 **AI와 일하는 방법**이 넓어졌습니다. 주차별 세부 비교는 아래 표에 있습니다.

### 발전 흐름

처음에는 claude.ai에서 프롬프트만으로 한 페이지를 만들었고, 주차가 지날수록 **기획(PRD) → 단계별 구현 → 테스트 → 규칙(메모리) → 자동화(커스텀 명령어)** 순서로 작업 방식이 넓어졌습니다.

| 주차 | 결과물 | 새로 배운 작업 방식 | 핵심 기능 | 앞 주차에서 이어진 것 |
|---|---|---|---|---|
| 1 | 시작 홈페이지 | claude.ai 아티팩트, 프롬프트로 다듬기 | 시계, 구글 검색, 날씨·뉴스(공개 API), 할 일, 다크 모드 | — |
| 2 | 마케팅 포트폴리오 | 5W1H로 PRD 작성 → 뼈대·기능·디자인·점검 4단계 | 9개 섹션, Before/After 차트, 케이스 필터, 폼 검증 | 1주차의 "요청 → 확인 → 수정" 사이클을 PRD로 체계화 |
| 3 | 손글씨 숫자 인식 | Claude Code, `/init`, `#` 메모리, 계층형 CLAUDE.md | 데스크톱(Tkinter)·웹(Canvas) 두 버전, 실시간 예측, 일치 테스트 | 처음으로 Python·테스트(pytest)를 사용 |
| 4 | 할 일 관리 앱 My Tasks | PRD를 5단계 프롬프트로 나눠 Claude Code에서 순서대로 구현 | 카테고리·우선순위, 진행률 대시보드, 새로고침 후 유지, JSON 백업 | 2주차 PRD 방식 + 3주차 Claude Code |
| 5 | 자동 카테고리 분류 | `claude --resume`로 이어서 작업, `/context`·`/compact` | 키워드 점수로 카테고리 추천, 확인 창, 자동 재분류, 분류 설정 | 4주차 앱에 기능 추가 |
| 6 | 데스크톱 레이아웃 | 화면 캡처 이미지 입력, `@` 파일 참조 | 사이드바 \| 목록 \| 대시보드 3단, 폭에 따라 2단·1단 | 5주차와 같은 `core.js`를 공유 |
| 7 | 상식 퀴즈 | `/memory`로 교차 검증 가이드라인 저장, `/clear` 후 재점검 | 40문제, 즉시 해설, 점수·TOP 10 | AI가 만든 콘텐츠의 사실 검증 |
| 8 | 게임 확장 + 커스텀 명령어 | `.claude/commands`, `$ARGUMENTS`, `$1` `$2` | 스피드(15초·힌트)·카테고리 모드, `/quiz-validate`·`/quiz-range`·`/quiz-add` | 7주차 가이드라인을 명령어로 자동화 |

```mermaid
flowchart LR
    W1["1주차<br/>시작 페이지<br/>(아티팩트)"] --> W2["2주차<br/>포트폴리오<br/>(PRD·4단계)"]
    W2 --> W3["3주차<br/>숫자 인식<br/>(Claude Code·테스트)"]
    W3 --> W4["4주차<br/>투두 앱<br/>(5단계 프롬프트)"]
    W4 --> W5["5주차<br/>자동 분류"]
    W5 --> W6["6주차<br/>데스크톱 레이아웃"]
    W6 --> W7["7주차<br/>퀴즈·검증 가이드라인"]
    W7 --> W8["8주차<br/>게임 확장·커스텀 명령어"]
```

```mermaid
flowchart LR
    subgraph Web["claude.ai (기획·프로토타입)"]
        A1[프롬프트 / 5W1H] --> A2[PRD 작성]
        A2 --> A3[아티팩트 생성·게시]
        A2 --> A4[단계별 프롬프트 변환]
    end
    subgraph Code["Claude Code (구현)"]
        B1["/init → CLAUDE.md"] --> B2[단계별 프롬프트 실행]
        B2 --> B3[테스트·수정]
        B3 --> B4["/memory 규칙 저장"]
        B4 --> B5[".claude/commands 자동화"]
    end
    A3 --> W1[1·2주차]
    A4 --> B1
    B3 --> S1[3~7주차]
    B5 --> S3[8주차]
```

### 주차별 제출·수정·추가 실습 이력

1~8주차 결과물은 2026-10-28에 이 저장소로 제출했고, 2026-12-07에 실행 가이드·스크린샷·테스트를 보완했습니다. 2026-12-07 보완에서 **기능 코드를 바꾼 곳은 2주차 CSS 한 줄뿐**입니다. 2026-12-08 점검에서는 **5주차 `core.js`의 JSON 가져오기·자동 재분류 보안 문제 1건**을 고쳤습니다 (아래 [4장](#4-검증-결과)). 같은 날 주차별 회고를 [`docs/retrospective-week01-08.md`](docs/retrospective-week01-08.md)로 정리했습니다 ([11장](#11-18주차-회고)).

| 주차 | 최초 제출 (2026-10-28) | 같은 앱을 이어서 한 추가 실습 | 2026-12-07 수정 | 2026-12-07 추가 |
|---|---|---|---|---|
| 1 | 아티팩트 + `index.html` | — | 없음 | PRD(사후 정리), PROMPTS, CLAUDE.md, 스크린샷 6장 |
| 2 | PRD + 포트폴리오 | — | **`style.css` 케이스 필터 버그 수정** | PROMPTS, CLAUDE.md, 스크린샷 7장 |
| 3 | 데스크톱·웹 두 버전 (제출 전 모듈 분리·`model.js`·일치 테스트) | — | 없음 | PRD(사후 정리), PROMPTS, 스크린샷 11장, 데스크톱 캡처 도구 |
| 4 | My Tasks **제출 원본** | 5·6주차에서 이 앱을 확장 | 없음 | PRD(복원 정리), PROMPTS(단계 요약), CLAUDE.md, 스크린샷 8장 |
| 5·6 | 4주차 앱 + 자동 분류 + 데스크톱 화면 (제출 전 `core.js`로 구조 정리) | 4주차 앱의 확장판 | 없음 | PRD(사후 정리), PROMPTS, 스크린샷 13장 |
| 7·8 | 퀴즈 40문제 + 게임 모드 + 명령어 3개 | 8주차가 7주차 게임을 확장 | `/quiz-add`에 마지막 검증 단계(`node --test`) 추가 | PRD(복원 정리), PROMPTS, **데이터 테스트 6개**, 스크린샷 9장 |

---

## 2. 교수님용 실행 가이드

이 장만 위에서 아래로 따라 하면 1~8주차를 모두 실행해 볼 수 있습니다. 단계마다 **실행 → 따라 해 보기 → 이렇게 보이면 정상(스크린샷)** 순서로 적었습니다.

### 실행 순서 4단계

| 순서 | 할 일 | 걸리는 시간 | 바로 가기 |
|:---:|---|---|---|
| 1 | **환경 설정** — 브라우저만 있으면 1~8주차 웹 앱 전부 실행. Python·Node.js·Claude Code는 3주차 데스크톱·테스트·8주차 명령어에만 필요 | 0분 (브라우저만) ~ 10분 | [사전 요구사항](#사전-요구사항) · [환경 설정 명령어](#환경-설정-명령어-windows-기준) |
| 2 | **저장소 준비** — 설치 없이 웹 주소로 열거나, ZIP·`git clone`으로 받기 | 1~2분 | [0단계](#0단계--저장소-받기) |
| 3 | **실행 진입점 확인** — 주차별로 더블 클릭할 파일, 명령어, 웹 주소 | — | [실행 진입점](#실행-진입점-한눈에-보기) |
| 4 | **단계별 실행과정** — 1~8단계를 차례로 따라 하며 [확인표](#단계별-실행-결과-확인표)와 스크린샷으로 결과 비교, 마지막에 자동 테스트(선택) | 주차당 2~5분 | [1단계](#1단계--1주차-나만의-시작-홈페이지) → … → [8단계](#8단계--8주차-게임-확장과-커스텀-명령어) → [마무리](#마무리--테스트-실행과-데이터-초기화) |

> 각 단계의 「실습 화면과 시연 영상」 표에서 **왼쪽 스크린샷은 지금 바로 볼 수 있고**, 오른쪽 시연 영상 칸은 촬영·업로드 전이라 장면 설명과 저장 경로만 적혀 있습니다 ([3장](#3-시연-영상)).

### 사전 요구사항

| 필요한 것 | 쓰는 곳 | 확인 방법 | 없을 때 |
|---|---|---|---|
| 웹 브라우저 (Chrome·Edge 권장) | 1~8주차 웹 앱 전부 | — | 필수 |
| 인터넷 연결 | GitHub Pages 실행, 1주차 실시간 날씨·뉴스, 3주차 첫 학습 시 MNIST 다운로드 | — | 로컬 파일로 열면 대부분 오프라인 동작 (1주차는 예시 데이터로 대체) |
| Python 3.10 이상 | 3주차 데스크톱 버전, 3주차 테스트 | `python --version` | [python.org](https://www.python.org/downloads/)에서 설치, 설치 화면에서 **Add python.exe to PATH** 체크 |
| Node.js 18 이상 | 5·6주차, 7·8주차 테스트 (`node --test`) | `node --version` | 테스트를 돌리지 않으면 없어도 됨 |
| Claude Code | 8주차 커스텀 명령어 직접 실행 | `claude --version` | 명령어 파일 내용만 보는 것은 브라우저로 가능 |
| (선택) Playwright + Chromium | 3주차 일치 테스트 7개, 스크린샷 재촬영 | `python -m playwright --version` | 없으면 일치 테스트 7개는 자동으로 건너뜀 |

> 웹 앱은 HTML·CSS·JavaScript만 사용합니다. **설치·빌드·서버가 필요 없고** `index.html`을 더블 클릭하면 실행됩니다. Python은 3주차에만 필요합니다.

#### 환경 설정 명령어 (Windows 기준)

웹 앱만 확인할 때는 이 절을 건너뛰어도 됩니다. 아래는 3주차 데스크톱 버전, 자동 테스트, 8주차 커스텀 명령어를 직접 실행할 때만 필요합니다.

**1) 설치 확인** — 명령 프롬프트(cmd) 또는 PowerShell에서 실행해 버전이 나오면 이미 설치된 것입니다.
```bash
python --version      # Python 3.10 이상 (3주차)
node --version        # Node.js 18 이상 (5·6주차, 7·8주차 테스트)
claude --version      # Claude Code (8주차 커스텀 명령어)
```

**2) 없는 것만 설치**

| 도구 | 설치 방법 | 설치 후 확인 |
|---|---|---|
| Python 3.10+ | [python.org](https://www.python.org/downloads/)에서 설치 파일 실행 → 첫 화면에서 **Add python.exe to PATH** 체크 | 새 터미널에서 `python --version` |
| Node.js 18+ | [nodejs.org](https://nodejs.org/)에서 LTS 버전 설치 | 새 터미널에서 `node --version` |
| Claude Code | 아래 설치 명령 한 줄 ([공식 설치 안내](https://code.claude.com/docs/en/setup)) | 새 터미널에서 `claude --version` → 처음 `claude` 실행 시 브라우저로 로그인 (Pro 이상 유료 플랜 또는 Console 계정 필요) |

```bash
irm https://claude.ai/install.ps1 | iex             # Windows PowerShell
curl -fsSL https://claude.ai/install.sh | bash      # macOS / Linux
```

**3) 3주차 라이브러리 (처음 한 번)**
```bash
cd Week03-DigitRecognition
pip install -r requirements.txt                       # numpy, Pillow, pytest 등
pip install playwright && python -m playwright install chromium   # (선택) 일치 테스트 7개·스크린샷 재촬영용
```
배치 파일 `desktop_version/install_requirements.bat`을 더블 클릭해도 같은 라이브러리가 설치됩니다. Node.js 테스트는 추가 설치가 필요 없습니다(`node --test` 내장).

### 0단계 · 저장소 받기

**방법 A — 설치 없이 바로 보기:** 아래 [실행 진입점](#실행-진입점-한눈에-보기) 표의 GitHub Pages 링크를 누릅니다. (3주차 데스크톱 버전과 8주차 명령어는 제외)

**방법 B — 내 컴퓨터에서 실행하기**

1. 저장소 페이지에서 **Code → Download ZIP**을 누르거나, Git이 있으면 아래 명령을 실행합니다.
   ```bash
   git clone https://github.com/racoon809/AI-Application-Practice.git
   cd AI-Application-Practice
   ```

2. ZIP으로 받았다면 `C:\AI-Application-Practice`처럼 **한글·공백이 없는 짧은 경로**에 압축을 풉니다. (3주차 배치 파일이 한글 경로에서 실패할 수 있음)
3. `.claude` 폴더는 점(.)으로 시작해 숨김 폴더처럼 보일 수 있습니다. 탐색기 **보기 → 표시 → 숨긴 항목**을 켜면 8주차 명령어 파일이 보입니다.

### 실행 진입점 한눈에 보기

| 단계 | 주차 | 진입점 (더블 클릭 또는 실행) | 명령어로 실행 | GitHub Pages |
|---|---|---|---|---|
| 1 | 1 | `Week01-StartPage/index.html` | — | [열기](https://racoon809.github.io/AI-Application-Practice/Week01-StartPage/) |
| 2 | 2 | `Week02-Portfolio/index.html` | — | [열기](https://racoon809.github.io/AI-Application-Practice/Week02-Portfolio/) |
| 3 | 3 데스크톱 | `Week03-DigitRecognition/desktop_version/run_digit_recognition.bat` | `python digit_recognition.py` | — (Python 필요) |
| 3 | 3 웹 | `Week03-DigitRecognition/web_version/index.html` | `python server.py` | [열기](https://racoon809.github.io/AI-Application-Practice/Week03-DigitRecognition/web_version/) |
| 4 | 4 | `Week04-TodoApp/index.html` | — | [열기](https://racoon809.github.io/AI-Application-Practice/Week04-TodoApp/) |
| 5 | 5 | `Week05-06-SmartTodo/week05/index.html` | — | [열기](https://racoon809.github.io/AI-Application-Practice/Week05-06-SmartTodo/week05/) |
| 6 | 6 | `Week05-06-SmartTodo/week06/index.html` | — | [열기](https://racoon809.github.io/AI-Application-Practice/Week05-06-SmartTodo/week06/) |
| 7 | 7 | `Week07-08-QuizGame/index.html` | — | [열기](https://racoon809.github.io/AI-Application-Practice/Week07-08-QuizGame/) |
| 8 | 8 | `Week07-08-QuizGame/.claude/commands/*.md` | `cd Week07-08-QuizGame` → `claude` → `/quiz-validate` | — (Claude Code 필요) |

> 스크린샷은 2026-12-07에 각 앱을 실제로 실행·조작해 찍었습니다. 캡처 환경은 외부 인터넷이 막혀 있어 글꼴이 시스템 글꼴로 보입니다. 자세한 내용은 [5장](#5-캡처-환경과-문서-출처-안내)에 있습니다.

### 단계별 실행 결과 확인표

각 단계에서 **이 조작을 했을 때 이 결과가 나오면 정상**입니다. 오른쪽 스크린샷과 비교하면 되고, 자세한 순서는 아래 1~8단계에 있습니다.

| 단계 | 핵심 조작 | 기대 결과 (정상) | 비교할 스크린샷 |
|:---:|---|---|---|
| 1 | 할 일 입력 → 체크 → `F5` / 지역을 목포로 / 다크 모드 | 할 일이 새로고침 후에도 남음, 날씨 카드 지역 변경, 어두운 테마 | [02_todo_widget](Week01-StartPage/screenshots/02_todo_widget.png) · [03_weather_mokpo](Week01-StartPage/screenshots/03_weather_mokpo.png) · [05_dark_mode](Week01-StartPage/screenshots/05_dark_mode.png) |
| 2 | 케이스 필터 [퍼포먼스] → [콘텐츠] → [전체] / 빈 문의 폼 제출 | 카드 1장 → 2장 → 3장, 폼 아래 안내 문구 | [04_case_filter_content](Week02-Portfolio/screenshots/04_case_filter_content.png) · [05_contact_validation](Week02-Portfolio/screenshots/05_contact_validation.png) |
| 3 웹 | 캔버스에 숫자 3을 그림 | 획마다 예측이 바뀌고 `3`과 확률 막대 표시 | [web_03_digit3_live](Week03-DigitRecognition/screenshots/web_03_digit3_live.png) |
| 3 데스크톱 | `run_digit_recognition.bat` → 숫자 3 그리기 → `Ctrl+Z` | `Predicted Digit 3`, 신뢰도 99.98%, 획 취소 후 재예측 | [desktop_03_digit3_result](Week03-DigitRecognition/screenshots/desktop_03_digit3_result.png) · [desktop_04_undo_stroke](Week03-DigitRecognition/screenshots/desktop_04_undo_stroke.png) |
| 4 | 할 일 3~5개 추가 → 1~2개 완료 → `F5` | 진행률 대시보드 갱신, 새로고침 후 목록·완료 유지, 입력 폼만 비워짐 | [02_tasks_dashboard](Week04-TodoApp/screenshots/02_tasks_dashboard.png) · [05_after_reload_persisted](Week04-TodoApp/screenshots/05_after_reload_persisted.png) |
| 5 | 카테고리 **개인**으로 「내일 회사 스케줄 확인」 입력 → [추가] | 입력창 아래 업무 추천 힌트, 업무로 바꿀지 묻는 확인 창 | [w05_02_smart_hint](Week05-06-SmartTodo/screenshots/w05_02_smart_hint.png) · [w05_03_suggest_dialog](Week05-06-SmartTodo/screenshots/w05_03_suggest_dialog.png) |
| 6 | 창 폭 1440 → 1100 → 400px | 3단 → 2단 → 1단 전환, 5주차 할 일이 그대로 보임 | [w06_01_desktop_1440](Week05-06-SmartTodo/screenshots/w06_01_desktop_1440.png) · [w06_04_tablet_1100](Week05-06-SmartTodo/screenshots/w06_04_tablet_1100.png) · [w06_05_mobile_400](Week05-06-SmartTodo/screenshots/w06_05_mobile_400.png) |
| 7 | 이름 입력 → 클래식 → 보기 선택 | 정답은 초록, 오답은 빨강, 해설 즉시 표시 | [03_feedback_correct](Week07-08-QuizGame/screenshots/03_feedback_correct.png) · [04_feedback_wrong](Week07-08-QuizGame/screenshots/04_feedback_wrong.png) |
| 8 게임 | 스피드 퀴즈 → [힌트] / 끝까지 풀기 | 15초 타이머 막대, 힌트 시 -5점, 결과 화면에 TOP 10 | [05_speed_timer_hint](Week07-08-QuizGame/screenshots/05_speed_timer_hint.png) · [07_result_ranking](Week07-08-QuizGame/screenshots/07_result_ranking.png) |
| 8 명령어 | `cd Week07-08-QuizGame` → `claude` → `/quiz-range 1 20` | 1~20번 난이도·정답 위치·분야 분포 표 (터미널 출력이라 스크린샷 없음) | [명령어 파일](Week07-08-QuizGame/.claude/commands/) |
| 마무리 | `python -m pytest -q` · `node --test` ×2 | 50 passed · 9 pass · 6 pass (합계 65개) | [D. 테스트 결과](#d-테스트-결과) |

---

### 1단계 · 1주차 나만의 시작 홈페이지

**폴더** [Week01-StartPage](Week01-StartPage/) · **배운 것** 아티팩트, 프롬프트, 게시, 커스터마이즈 · **문서** [README](Week01-StartPage/README.md) · [실행 화면](Week01-StartPage/SCREENSHOTS.md) · [PRD](Week01-StartPage/PRD.md) · [프롬프트](Week01-StartPage/PROMPTS.md)

**실습 화면과 시연 영상**

| 대표 실습 화면 | 시연 영상 |
|:---:|:---|
| <img src="Week01-StartPage/screenshots/01_main_light.png" alt="시작 페이지 한 바퀴" width="300"> | **V1 · 시작 페이지 한 바퀴** — `촬영 예정`<br>장면: 할 일 추가 → 지역 목포로 변경 → 검색 → 다크 모드<br>저장 경로: `Week01-StartPage/media/demo.mp4` (15~30초, .mp4 H.264, 10MB 이하) |

| 실행 | 방법 |
|---|---|
| 로컬 | `Week01-StartPage/index.html` 더블 클릭 |
| GitHub Pages | https://racoon809.github.io/AI-Application-Practice/Week01-StartPage/ |
| Claude 아티팩트 | https://claude.ai/artifact/4evmxAcH7cLU5dCWqq8QWw |

**핵심 기능** 실시간 시계·날짜 · 구글 검색바(새 탭) · 지역별 날씨와 4일 예보(Open-Meteo) · 기술 뉴스 6개(Hacker News) · 오늘의 할 일 · 메모지 2열 배치 · 다크 모드

**따라 해 보기**

1. 페이지를 열면 시계·할 일·날씨·뉴스 카드 4개가 두 개씩 배치됩니다.
2. 「오늘의 할 일」에 할 일을 적고 Enter → 체크 → 새로고침해도 남아 있는지 봅니다.
3. 날씨 카드의 지역을 **목포**로 바꿉니다.
4. 검색바에 검색어를 넣고 Enter → 구글 검색 결과가 새 탭으로 열립니다.
5. 오른쪽 위 **[다크 모드]**를 누르고, 창 폭을 줄여 카드가 1열이 되는지 봅니다.

| ① 메인 화면 | ② 할 일 추가·완료 | ③ 목포 날씨 |
|:---:|:---:|:---:|
| ![1주차 메인](Week01-StartPage/screenshots/01_main_light.png) | ![할 일](Week01-StartPage/screenshots/02_todo_widget.png) | ![날씨](Week01-StartPage/screenshots/03_weather_mokpo.png) |
| **④ 검색바** | **⑤ 다크 모드** | **⑥ 모바일 1열** |
| ![검색](Week01-StartPage/screenshots/04_search_bar.png) | ![다크](Week01-StartPage/screenshots/05_dark_mode.png) | <img src="Week01-StartPage/screenshots/06_mobile.png" alt="모바일" width="160"> |

> 스크린샷의 날씨·뉴스는 인터넷이 막힌 환경에서 앱이 보여 주는 **오프라인 대체 화면**(예시 데이터, 뉴스 사이트 바로가기)입니다. GitHub Pages나 인터넷이 되는 컴퓨터에서 열면 실시간 값이 나옵니다. Claude 아티팩트 안에서도 외부 요청이 막히면 같은 대체 화면이 나옵니다.

### 2단계 · 2주차 마케팅 포트폴리오

**폴더** [Week02-Portfolio](Week02-Portfolio/) · **배운 것** 5W1H, PRD, 뼈대→기능→디자인→점검 4단계 전략 · **문서** [README](Week02-Portfolio/README.md) · [실행 화면](Week02-Portfolio/SCREENSHOTS.md) · [PRD](Week02-Portfolio/PRD.md) · [프롬프트](Week02-Portfolio/PROMPTS.md)

**실습 화면과 시연 영상**

| 대표 실습 화면 | 시연 영상 |
|:---:|:---|
| <img src="Week02-Portfolio/screenshots/04_case_filter_content.png" alt="포트폴리오 스크롤 + 필터" width="300"> | **V2 · 포트폴리오 스크롤 + 필터** — `촬영 예정`<br>장면: 메뉴 이동 → 퍼포먼스(1장)·콘텐츠(2장) 필터 → 폼 검증<br>저장 경로: `Week02-Portfolio/media/demo.mp4` (15~30초, .mp4 H.264, 10MB 이하) |

| 실행 | 방법 |
|---|---|
| 로컬 | `Week02-Portfolio/index.html` 더블 클릭 |
| GitHub Pages | https://racoon809.github.io/AI-Application-Practice/Week02-Portfolio/ |
| Claude 아티팩트 | https://claude.ai/artifact/Lkdq7n5qtsNyY6HBGiTiC1 |

**결과물** [PRD.md](Week02-Portfolio/PRD.md)(5W1H 기획서) + `index.html`(PRD의 9개 섹션 ID를 그대로 구현)
**핵심 기능** 고정 내비게이션 · Before/After 차트 · 3년 성과 타임라인 · 숙련도 막대 · 케이스 분야 필터 · 연락처 복사 · 문의 폼 검증 · 섹션별 색상 톤 · 다크 모드

**따라 해 보기**

1. 첫 화면에서 이름·포지션·대표 성과와 Before/After 차트를 확인합니다 (PRD의 "3초" 목표).
2. 상단 메뉴를 눌러 각 섹션으로 이동합니다.
3. 「대표 프로젝트 3선」에서 **[퍼포먼스] → [콘텐츠] → [전체]**를 차례로 누릅니다. 카드가 1장 → 2장 → 3장으로 바뀌면 정상입니다.
4. 빈 문의 폼으로 **[문의 내용 정리하기]**를 눌러 안내 문구를 확인합니다.
5. 맨 아래 토글로 다크 모드를 켭니다.

| ① 첫 화면 | ② 성과 요약 | ③ 케이스 필터 (콘텐츠) |
|:---:|:---:|:---:|
| ![첫 화면](Week02-Portfolio/screenshots/01_hero.png) | ![성과](Week02-Portfolio/screenshots/03_performance_metrics.png) | ![필터](Week02-Portfolio/screenshots/04_case_filter_content.png) |
| **④ 문의 폼 검증** | **⑤ 다크 모드** | **⑥ 모바일** |
| ![폼](Week02-Portfolio/screenshots/05_contact_validation.png) | ![다크](Week02-Portfolio/screenshots/06_dark_mode.png) | <img src="Week02-Portfolio/screenshots/07_mobile.png" alt="모바일" width="160"> |

전체 페이지 한 장 보기: [02_full_page.png](Week02-Portfolio/screenshots/02_full_page.png)

> **2026-12-07 버그 수정** — 원래 제출본은 케이스 필터를 눌러도 카드가 숨겨지지 않았습니다. `.case { display: grid }`가 HTML `hidden` 속성을 덮어썼기 때문입니다. [`Week02-Portfolio/style.css`](Week02-Portfolio/style.css) 118행에 `.case[hidden] { display: none; }`을 추가했고, Playwright로 다시 눌러 보았습니다.
>
> | 필터 | 수정 전 (보이는 카드) | 수정 후 |
> |---|:---:|:---:|
> | 퍼포먼스 | 3 | **1** |
> | 콘텐츠 | 3 | **2** |
> | 전체 | 3 | 3 |

### 3단계 · 3주차 손글씨 숫자 인식

**폴더** [Week03-DigitRecognition](Week03-DigitRecognition/) · **배운 것** Claude Code 설치, `/init`, `CLAUDE.md`, `#` 메모리, 계층형 CLAUDE.md · **문서** [README](Week03-DigitRecognition/README.md) · [실행 화면](Week03-DigitRecognition/SCREENSHOTS.md) · [PRD](Week03-DigitRecognition/PRD.md) · [프롬프트](Week03-DigitRecognition/PROMPTS.md) · [문제 해결](Week03-DigitRecognition/TROUBLESHOOTING.md)

**실습 화면과 시연 영상**

| 대표 실습 화면 | 시연 영상 |
|:---:|:---|
| <img src="Week03-DigitRecognition/screenshots/web_03_digit3_live.png" alt="숫자 실시간 인식 (웹)" width="300"> | **V3 · 숫자 실시간 인식 (웹)** — `촬영 예정`<br>장면: 3과 7을 그리며 획마다 예측·확률 막대가 바뀌는 모습<br>저장 경로: `Week03-DigitRecognition/media/demo-web.mp4` (15~30초, .mp4 H.264, 10MB 이하) |
| <img src="Week03-DigitRecognition/screenshots/desktop_03_digit3_result.png" alt="데스크톱 첫 실행" width="180"> | **V4 · 데스크톱 첫 실행** — `촬영 예정`<br>장면: bat 더블 클릭 → MNIST 학습 진행 → 숫자 인식 → Ctrl+Z<br>저장 경로: `Week03-DigitRecognition/media/demo-desktop.mp4` (15~30초, .mp4 H.264, 10MB 이하) |

마우스로 그린 0~9 숫자를 MNIST로 학습한 신경망(784→128→10)이 인식해 예측 숫자, 신뢰도, 숫자별 확률을 보여 줍니다.

**두 방식을 함께 쓰는 이유:** 데스크톱은 NumPy·Pillow만으로 실행되도록 신경망을 직접 구현했고, 웹은 설치·서버 없이 브라우저에서 바로 예측하도록 scikit-learn으로 학습한 가중치를 `model.js`로 내보냈습니다. 두 버전이 같은 28×28 입력을 만드는지는 [`tests/test_parity.py`](Week03-DigitRecognition/tests/test_parity.py)가 자동으로 확인합니다.

#### 3-A. 웹 버전 (설치 없음, 먼저 권장)

| 방법 | 실행 |
|---|---|
| 서버 없이 | `web_version/index.html` 더블 클릭 — `model.js`의 학습된 가중치로 바로 예측, GitHub Pages에서도 동작 |
| 배치 파일 | `run_web_server.bat` 더블 클릭 — 라이브러리 자동 설치 → `http://localhost:8000` 자동으로 열림 |
| 명령어 | `cd Week03-DigitRecognition\web_version` → `pip install -r requirements.txt` → `python server.py` (`--port 5000`으로 포트 변경) |
| 정적 서버 | `cd Week03-DigitRecognition\web_version` → `python -m http.server 8000` — 라이브러리 없이 `model.js`로 예측 |

**따라 해 보기**

1. 페이지를 열고 하단에 `MNIST test accuracy: 98.14%`가 보일 때까지 기다립니다.
2. 아무것도 그리지 않고 **[Recognize]** → 안내 문구가 나옵니다.
3. 흰 캔버스에 숫자를 그립니다. `Live prediction`이 켜져 있어 획마다 예측이 바뀝니다.
4. **[Clear]**(`Esc`)로 지우고 다른 숫자를 그려 봅니다.

| ① 첫 화면 | ② 빈 캔버스 경고 | ③ 숫자 3 실시간 예측 |
|:---:|:---:|:---:|
| ![웹 첫 화면](Week03-DigitRecognition/screenshots/web_01_initial.png) | ![웹 경고](Week03-DigitRecognition/screenshots/web_02_empty_warning.png) | ![웹 3](Week03-DigitRecognition/screenshots/web_03_digit3_live.png) |
| **④ 숫자 1** | **⑤ 모바일에서 숫자 7** | |
| ![웹 1](Week03-DigitRecognition/screenshots/web_04_digit1.png) | <img src="Week03-DigitRecognition/screenshots/web_05_mobile_digit7.png" alt="모바일 7" width="160"> | |

#### 3-B. 데스크톱 버전 (Python 필요, Tkinter + NumPy)

| 방법 | 실행 |
|---|---|
| 배치 파일 | ① `desktop_version/install_requirements.bat` 더블 클릭(처음 한 번) → ② `run_digit_recognition.bat` 더블 클릭 |
| 명령어 | `cd Week03-DigitRecognition` → `pip install -r requirements.txt` → `cd desktop_version` → `python digit_recognition.py` |
| 옵션 | `--retrain`(다시 학습), `--epochs 15`(학습 횟수) |

**따라 해 보기**

1. 처음 실행하면 MNIST(약 11MB)를 내려받아 학습합니다(약 40초, 진행 상황이 창에 표시됨). 두 번째부터는 저장된 가중치로 바로 열립니다.
2. 안내 문구가 `Draw a digit and click 'Recognize'`로 바뀌면 준비 완료입니다.
3. 숫자를 그리면 `Predicted Digit`, `Confidence`, 28×28 모델 입력, 0~9 확률 막대가 갱신됩니다.
4. `Ctrl+Z`(또는 [Undo])로 마지막 획을 지우면 남은 획으로 다시 예측합니다. `Enter` 인식, `Esc` 지우기.
5. 작게, 구석에 그려도 크롭·무게중심 정렬 뒤 인식되는지 봅니다.

| ① 준비 완료 | ② 빈 화면 경고 | ③ 숫자 3 → 99.98% |
|:---:|:---:|:---:|
| <img src="Week03-DigitRecognition/screenshots/desktop_01_ready.png" alt="준비" width="200"> | <img src="Week03-DigitRecognition/screenshots/desktop_02_empty_warning.png" alt="경고" width="200"> | <img src="Week03-DigitRecognition/screenshots/desktop_03_digit3_result.png" alt="3" width="200"> |
| **④ Undo 후 재예측** | **⑤ 숫자 7 → 99.99%** | **⑥ 구석의 작은 4 → 98.46%** |
| <img src="Week03-DigitRecognition/screenshots/desktop_04_undo_stroke.png" alt="Undo" width="200"> | <img src="Week03-DigitRecognition/screenshots/desktop_05_digit7_result.png" alt="7" width="200"> | <img src="Week03-DigitRecognition/screenshots/desktop_06_small_digit4.png" alt="작은 4" width="200"> |

> 데스크톱 스크린샷은 MNIST를 내려받을 수 없는 환경에서 찍었습니다. 그래서 **웹 버전의 학습 가중치(`model.js`, 같은 784-128-10 구조)를 임시 복사본에서 데스크톱 `.npz` 형식으로 변환해** 실제 Tkinter 창을 띄웠습니다. 저장소 파일은 바꾸지 않았습니다. 가상 화면이라 창 제목 표시줄은 보이지 않습니다. Windows에서 처음 실행하면 직접 학습한 가중치를 씁니다.

`run_digit_recognition.bat`은 `python`이 없으면 `py -3`를 찾고, 라이브러리가 없으면 `install_requirements.bat`을 자동 호출합니다. 실행이 안 되면 [TROUBLESHOOTING.md](Week03-DigitRecognition/TROUBLESHOOTING.md)를 단계별로 확인하세요.

### 4단계 · 4주차 할 일 관리 앱 My Tasks

**폴더** [Week04-TodoApp](Week04-TodoApp/) · **배운 것** 단계별 프롬프트 전략, `/status`, `/model`, `/help` · **문서** [README](Week04-TodoApp/README.md) · [실행 화면](Week04-TodoApp/SCREENSHOTS.md) · [PRD](Week04-TodoApp/PRD.md) · [프롬프트](Week04-TodoApp/PROMPTS.md)

**실습 화면과 시연 영상**

| 대표 실습 화면 | 시연 영상 |
|:---:|:---|
| <img src="Week04-TodoApp/screenshots/05_after_reload_persisted.png" alt="새로고침 후 유지" width="300"> | **V5 · 새로고침 후 유지** — `촬영 예정`<br>장면: 일정 추가 → 완료 체크 → F5 → 목록 유지, 입력 폼만 비워짐<br>저장 경로: `Week04-TodoApp/media/demo.mp4` (15~30초, .mp4 H.264, 10MB 이하) |

| 실행 | 방법 |
|---|---|
| 로컬 | `Week04-TodoApp/index.html` 더블 클릭 |
| GitHub Pages | https://racoon809.github.io/AI-Application-Practice/Week04-TodoApp/ |

PRD를 5단계 프롬프트로 나눠 Claude Code에서 순서대로 구현했습니다. 이 폴더는 **4주차 제출 원본**이고, 5·6주차 확장판은 [Week05-06-SmartTodo](Week05-06-SmartTodo/)에 있습니다.

| 단계 | 기능 |
|---|---|
| 1 | 할 일 추가·완료·삭제, 저장 |
| 2 | 업무/개인/공부 카테고리, 우선순위, 필터 |
| 3 | 전체·카테고리별 진행률 대시보드, 더블 클릭 수정 |
| 4 | 다크 모드, 완료 항목 일괄 삭제, 단축키, 삭제 실행 취소 |
| 5 | 정렬 6종(드래그 직접 정렬 포함), 오늘의 명언, JSON 내보내기/가져오기 |

**따라 해 보기**

1. 처음 열면 빈 목록(0개)으로 시작합니다.
2. 카테고리·우선순위를 골라 할 일을 3~5개 추가하고, 1~2개를 완료 체크합니다. 진행률이 함께 바뀝니다.
3. **[공부]** 필터(`Alt+4`)를 눌러 공부 항목만 봅니다.
4. 할 일 글자를 **더블 클릭**해 내용·카테고리·우선순위를 고칩니다 (`Enter` 저장, `Esc` 취소).
5. **`F5`로 새로고침** → 목록과 완료 체크가 그대로이고 '새 일정' 입력 폼만 비어 있으면 정상입니다.
6. **[완료 항목 삭제]** → 앱 자체 확인 창이 뜹니다. 다크 모드(`Alt+D`)도 켜 봅니다.

| ① 빈 목록 | ② 추가 후 대시보드 | ③ 공부 필터 | ④ 더블 클릭 수정 |
|:---:|:---:|:---:|:---:|
| ![빈 목록](Week04-TodoApp/screenshots/01_empty.png) | ![대시보드](Week04-TodoApp/screenshots/02_tasks_dashboard.png) | ![필터](Week04-TodoApp/screenshots/03_filter_study.png) | ![수정](Week04-TodoApp/screenshots/04_inline_edit.png) |
| **⑤ 새로고침 후 유지** | **⑥ 삭제 확인 창** | **⑦ 다크 모드** | **⑧ 모바일** |
| ![새로고침](Week04-TodoApp/screenshots/05_after_reload_persisted.png) | ![확인 창](Week04-TodoApp/screenshots/06_clear_confirm_modal.png) | ![다크](Week04-TodoApp/screenshots/07_dark_mode.png) | <img src="Week04-TodoApp/screenshots/08_mobile.png" alt="모바일" width="140"> |

단축키 `Alt+N` 새 일정 · `Alt+D` 테마 · `Alt+1~4` 필터 · 개발자 도구(`F12`) 콘솔에서 `evaluateApp()`을 실행하면 자체 점검 표가 나옵니다. 저장 방식은 [7장](#7-데이터-저장-방식-채점-가이드)에 있습니다.

### 5단계 · 5주차 자동 카테고리 분류

**폴더** [Week05-06-SmartTodo/week05](Week05-06-SmartTodo/week05/) · **배운 것** `claude --resume`, `-c`, Shift+Tab 자동 승인, `/context`, `/compact` · **문서** [README](Week05-06-SmartTodo/README.md) · [실행 화면](Week05-06-SmartTodo/SCREENSHOTS.md) · [PRD](Week05-06-SmartTodo/PRD.md) · [프롬프트](Week05-06-SmartTodo/PROMPTS.md)

**실습 화면과 시연 영상**

| 대표 실습 화면 | 시연 영상 |
|:---:|:---|
| <img src="Week05-06-SmartTodo/screenshots/w05_03_suggest_dialog.png" alt="자동 카테고리 분류" width="300"> | **V6 · 자동 카테고리 분류** — `촬영 예정`<br>장면: 「내일 회사 스케줄 확인」 입력 → 힌트 → 추천 창 → 자동 재분류<br>저장 경로: `Week05-06-SmartTodo/media/demo-week05.mp4` (15~30초, .mp4 H.264, 10MB 이하) |

| 실행 | 방법 |
|---|---|
| 로컬 | `Week05-06-SmartTodo/week05/index.html` 더블 클릭 |
| GitHub Pages | https://racoon809.github.io/AI-Application-Practice/Week05-06-SmartTodo/week05/ |

할 일 문장의 단어를 카테고리별 키워드 사전과 비교해 점수가 가장 높은 카테고리를 추천합니다. (코드: [core.js](Week05-06-SmartTodo/core.js)의 `[5주차]` 블록)

| 기능 | 동작 |
|---|---|
| 스마트 키워드 분석 | 입력하는 동안 추천 카테고리와 근거 키워드 표시 |
| 자동 분류 | 고른 카테고리와 추천이 다르면 확인 창 |
| 자동 재분류 | 기존 항목 중 바뀔 것만 골라 일괄 적용 |
| 분류 설정 | 켜기/끄기, 확인 후 적용/바로 적용, 카테고리별 내 키워드 추가 |

**따라 해 보기** (아래 입력은 [tests/core.test.js](Week05-06-SmartTodo/tests/core.test.js)에서도 자동 검사)

1. 처음 열면 예시 할 일 4개가 있습니다.
2. 카테고리를 **개인**으로 둔 채 「내일 회사 스케줄 확인」을 입력 → 입력창 아래에 업무 추천과 근거 키워드가 나타납니다.
3. **[추가]** → 확인 창에서 [업무(으)로 등록]을 고릅니다.
4. 「영화 보러 가기」를 업무로, 「중간고사 공부」를 개인으로 일부러 잘못 등록한 뒤 **[🔄 자동 재분류]** → 바뀔 항목만 목록으로 나옵니다.
5. **[⚙️ 분류 설정]**에서 켜기/끄기, 적용 방식, 내 키워드를 확인합니다.

| 입력 | 고른 카테고리 | 결과 |
|---|---|---|
| 내일 회사 스케줄 확인 | 개인 | 업무 추천 (회사, 스케줄) |
| 영화 보러 가기 | 업무 | 개인 추천 (영화) |
| 중간고사 공부 | 개인 | 공부 추천 |
| 우유 사기 | 개인 | 일치 키워드 없음 → 개인 그대로 |

| ① 메인 | ② 스마트 힌트 | ③ 추천 확인 창 |
|:---:|:---:|:---:|
| ![5주차 메인](Week05-06-SmartTodo/screenshots/w05_01_main.png) | ![힌트](Week05-06-SmartTodo/screenshots/w05_02_smart_hint.png) | ![추천 창](Week05-06-SmartTodo/screenshots/w05_03_suggest_dialog.png) |
| **④ 자동 재분류** | **⑤ 분류 설정** | **⑥ 다크 모드 · ⑦ 모바일** |
| ![재분류](Week05-06-SmartTodo/screenshots/w05_04_reclassify_dialog.png) | ![설정](Week05-06-SmartTodo/screenshots/w05_05_settings_dialog.png) | ![다크](Week05-06-SmartTodo/screenshots/w05_06_dark_mode.png) <img src="Week05-06-SmartTodo/screenshots/w05_07_mobile.png" alt="모바일" width="120"> |

### 6단계 · 6주차 데스크톱 레이아웃

**폴더** [Week05-06-SmartTodo/week06](Week05-06-SmartTodo/week06/) · **배운 것** 이미지 입력, `@` 파일 참조, `/config`, `/doctor`, `/export` · **문서** [README](Week05-06-SmartTodo/README.md) · [실행 화면](Week05-06-SmartTodo/SCREENSHOTS.md)

**실습 화면과 시연 영상**

| 대표 실습 화면 | 시연 영상 |
|:---:|:---|
| <img src="Week05-06-SmartTodo/screenshots/w06_01_desktop_1440.png" alt="반응형 레이아웃" width="300"> | **V7 · 반응형 레이아웃** — `촬영 예정`<br>장면: 창 폭 1440 → 1100 → 400px, 3단 → 2단 → 1단<br>저장 경로: `Week05-06-SmartTodo/media/demo-week06.mp4` (15~30초, .mp4 H.264, 10MB 이하) |

| 실행 | 방법 |
|---|---|
| 로컬 | `Week05-06-SmartTodo/week06/index.html` 더블 클릭 (1280px 이상 창 권장) |
| GitHub Pages | https://racoon809.github.io/AI-Application-Practice/Week05-06-SmartTodo/week06/ |

앱 화면 캡처를 Claude Code에 넣어 데스크톱 전체 화면용으로 바꾸도록 요청했습니다.
**핵심 기능** 사이드바(진행률 링·보기/카테고리 필터·분류·데이터 도구·다크 모드) \| 할 일 목록 \| 대시보드(카테고리 진행률·격언) 3단 · 화면 폭에 따라 2단·1단 자동 전환 · 5주차 자동 분류 그대로 사용

**코드 구조** 5주차와 6주차 화면은 공통 로직 [`core.js`](Week05-06-SmartTodo/core.js) 하나를 함께 쓰고, 화면마다 다른 부분(진행률 막대 / 진행률 링·목록 제목)만 각 폴더의 `ui.js`에 있습니다.

**따라 해 보기**

1. 넓은 창(1440px 정도)에서 열어 3단 레이아웃을 확인합니다. 5주차에서 추가한 할 일이 그대로 보입니다(같은 데이터 공유).
2. 업무를 고른 채 「영화 보러 가기」를 추가 → 5주차와 같은 추천 창이 뜹니다.
3. 사이드바 **[개인]** → 목록 제목이 「개인 할 일」로 바뀝니다.
4. 창 폭을 1100px → 400px로 줄이며 2단 → 1단 전환을 봅니다.

| ① 1440px 3단 | ② 추천 확인 창 | ③ 개인 필터 |
|:---:|:---:|:---:|
| ![1440](Week05-06-SmartTodo/screenshots/w06_01_desktop_1440.png) | ![추천](Week05-06-SmartTodo/screenshots/w06_02_suggest_dialog.png) | ![개인](Week05-06-SmartTodo/screenshots/w06_03_filter_personal.png) |
| **④ 1100px 2단** | **⑤ 400px 1단** | **⑥ 다크 모드** |
| ![1100](Week05-06-SmartTodo/screenshots/w06_04_tablet_1100.png) | <img src="Week05-06-SmartTodo/screenshots/w06_05_mobile_400.png" alt="400px" width="140"> | ![다크](Week05-06-SmartTodo/screenshots/w06_06_dark_mode.png) |

> **필터 옆 숫자는 남은(미완료) 할 일 수입니다.** 그래서 할 일 4개 중 1개를 끝낸 상태에서는 [전체] 옆에 3이 표시됩니다. 총 개수보다 작게 보이는 것은 의도된 동작이며 그대로 두었습니다.

### 7단계 · 7주차 상식 퀴즈와 할루시네이션 방지

**폴더** [Week07-08-QuizGame](Week07-08-QuizGame/) · **배운 것** `/memory`, `/clear`, 프로젝트 메모리 · **문서** [README](Week07-08-QuizGame/README.md) · [실행 화면](Week07-08-QuizGame/SCREENSHOTS.md) · [PRD](Week07-08-QuizGame/PRD.md) · [프롬프트](Week07-08-QuizGame/PROMPTS.md) · [CLAUDE.md(가이드라인)](Week07-08-QuizGame/CLAUDE.md)

**실습 화면과 시연 영상**

| 대표 실습 화면 | 시연 영상 |
|:---:|:---|
| <img src="Week07-08-QuizGame/screenshots/03_feedback_correct.png" alt="퀴즈 플레이" width="300"> | **V8 · 퀴즈 플레이** — `촬영 예정`<br>장면: 정답·오답 해설 → 스피드 15초·힌트 → 결과·TOP 10<br>저장 경로: `Week07-08-QuizGame/media/demo-quiz.mp4` (15~30초, .mp4 H.264, 10MB 이하) |

| 실행 | 방법 |
|---|---|
| 로컬 | `Week07-08-QuizGame/index.html` 더블 클릭 → 이름 입력 → 모드 선택 → **[게임 시작]** |
| GitHub Pages | https://racoon809.github.io/AI-Application-Practice/Week07-08-QuizGame/ |

**핵심 기능** 한국사·과학·지리·일반상식 40문제(분야별 10) · 보기 클릭 또는 키보드 `1`~`4` · 정답/오답과 해설 즉시 표시 · 최종 점수·정답률·분야별 결과 · TOP 10 순위

**할루시네이션 방지** [CLAUDE.md](Week07-08-QuizGame/CLAUDE.md)에 「퀴즈 문제 교차 검증 가이드라인」(정답 유일성 · 최상급 표현의 측정 기준 · 시점과 범위 · 교차 검증)을 저장하고, `/clear` 후 이 규칙만으로 전체 문제를 다시 점검했습니다.

- 예) 「**전통적 측정 기준으로** 세계에서 가장 긴 강은?」 → 나일강, 해설에 아마존강 논쟁 안내
- 문제마다 `basis` 필드에 적용한 기준을 기록 ([quiz-data.js](Week07-08-QuizGame/quiz-data.js))
- 정답 위치를 ①②③④에 10개씩 고르게 배치

**따라 해 보기**

1. 이름을 입력하고 **클래식**을 고른 뒤 **[게임 시작]**.
2. 보기를 고르면 바로 정답/오답과 해설이 나옵니다. 오답이면 고른 보기는 빨간색, 정답은 초록색입니다.
3. **[다음 문제]**로 넘어가며 몇 문제 풀어 봅니다. 끝까지 풀거나 [그만하기]로 결과를 봅니다.

| ① 시작 화면 | ② 문제 화면 | ③ 정답 해설 | ④ 오답 해설 |
|:---:|:---:|:---:|:---:|
| ![시작](Week07-08-QuizGame/screenshots/01_start.png) | ![문제](Week07-08-QuizGame/screenshots/02_question_classic.png) | ![정답](Week07-08-QuizGame/screenshots/03_feedback_correct.png) | ![오답](Week07-08-QuizGame/screenshots/04_feedback_wrong.png) |

### 8단계 · 8주차 게임 확장과 커스텀 명령어

**폴더** [Week07-08-QuizGame/.claude/commands](Week07-08-QuizGame/.claude/commands/) · **배운 것** `.claude/commands`, `$ARGUMENTS`, `$1` `$2`

**실습 화면과 시연 영상**

| 대표 실습 화면 | 시연 영상 |
|:---:|:---|
| <img src="Week07-08-QuizGame/screenshots/07_result_ranking.png" alt="커스텀 명령어" width="300"> | **V9 · 커스텀 명령어** — `촬영 예정`<br>장면: 터미널에서 /quiz-range 1 20 → /quiz-add 한국사 medium 미리보기 → node --test<br>※ 명령어는 터미널에서 동작해 캡처가 없어, 왼쪽은 8주차 게임 결과 화면입니다.<br>저장 경로: `Week07-08-QuizGame/media/demo-commands.mp4` (15~30초, .mp4 H.264, 10MB 이하) |

**게임 확장** 클래식(40문제) · 스피드 퀴즈(무작위 20문제, 15초, 남은 초 보너스, 힌트 -5점) · 카테고리 도전(10문제)

**따라 해 보기 — 게임**

1. **스피드 퀴즈**를 고르고 시작 → 상단 막대가 15초 동안 줄어듭니다. **[힌트]**(`H`)를 누르면 5점이 깎입니다.
2. 처음 화면으로 돌아가 **카테고리 도전** → 분야(예: 지리)를 골라 10문제를 끝까지 풉니다.
3. 결과 화면에서 점수·정답률·분야별 결과와 TOP 10 순위(방금 기록 강조)를 확인합니다.

| ⑤ 스피드 퀴즈 | ⑥ 카테고리 도전 선택 | ⑦ 결과와 TOP 10 |
|:---:|:---:|:---:|
| ![스피드](Week07-08-QuizGame/screenshots/05_speed_timer_hint.png) | ![카테고리](Week07-08-QuizGame/screenshots/06_category_mode_select.png) | ![결과](Week07-08-QuizGame/screenshots/07_result_ranking.png) |
| **⑧ 다크 모드** | **⑨ 모바일** | |
| ![다크](Week07-08-QuizGame/screenshots/08_dark_mode_result.png) | <img src="Week07-08-QuizGame/screenshots/09_mobile_question.png" alt="모바일" width="140"> | |

**따라 해 보기 — 커스텀 명령어** (Claude Code 필요)
```bash
cd Week07-08-QuizGame
claude
```
| 명령어 | 하는 일 | 파일 수정 |
|---|---|:---:|
| `/quiz-validate [카테고리]` | 최상급·모호한 표현을 찾아 기준 명시 여부 판정 (생략 시 전체) | ✗ |
| `/quiz-range 1 20` | 1~20번의 난이도·정답 위치·카테고리 분포 분석 | ✗ |
| `/quiz-add 한국사 medium` | 가이드라인을 지킨 새 문제를 미리보기 → 확인 후 추가 → `node --test`로 검증 | ✓ |

명령어 파일을 새로 만들거나 고친 뒤에는 `/exit` → `claude`로 다시 시작해야 목록에 나타납니다. 명령어는 터미널 안에서 동작해 자동 캡처에는 넣지 않았습니다. 자세한 사용법은 [Week07-08-QuizGame/README.md](Week07-08-QuizGame/README.md#커스텀-명령어-사용법-8주차)에 있습니다.

### 마무리 · 테스트 실행과 데이터 초기화

**자동 테스트 (선택)**
```bash
cd Week03-DigitRecognition && python -m pytest -q     # 50 passed
cd ../Week05-06-SmartTodo   && node --test            # 9 pass
cd ../Week07-08-QuizGame    && node --test            # 6 pass
```
3주차는 처음 한 번 `pip install -r requirements.txt`가 필요합니다. 일치 테스트 7개는 Playwright·Chromium이 있을 때만 실행되고, 없으면 자동으로 건너뜁니다. (`pip install playwright` → `python -m playwright install chromium`)

**처음 상태로 되돌리기** — 웹 앱은 브라우저 `localStorage`에 저장되므로 아래 중 하나를 쓰면 됩니다.

1. 시크릿(InPrivate) 창에서 열기 — 창을 닫으면 데이터가 모두 사라짐
2. 앱 안의 **[완료 항목 삭제]**, 퀴즈의 **[기록 초기화]** 버튼
3. 개발자 도구(`F12`) → Application → Local Storage → 해당 키 삭제

---

## 3. 시연 영상

스크린샷으로 보여 주기 어려운 **움직임**(실시간 예측, 타이머, 레이아웃 전환)은 15~30초 시연 영상으로 보완합니다. 영상마다 `V1`~`V9` 번호를 붙여 [2장](#2-교수님용-실행-가이드)의 각 단계, 주차별 `README.md`의 「시연 영상」, 주차별 `SCREENSHOTS.md`가 같은 번호로 서로 연결됩니다.

### V1~V9 현황

> **지금 볼 수 있는 것은 스크린샷 54장이고, 시연 영상은 촬영·업로드 후 아래 V1~V9 규칙에 따라 연결할 예정입니다.** 영상이 연결되기 전까지는 2장 각 단계의 스크린샷과 [단계별 실행 결과 확인표](#단계별-실행-결과-확인표)로 같은 동작을 확인할 수 있습니다.

**현재 현황: 9개 중 0개 완료** (2026-12-08 기준, 저장소에 영상 파일·링크 없음 — `media/` 폴더, `.mp4` 파일, YouTube·GitHub 영상 주소 모두 0개 확인). 아래 표의 상태는 `촬영 예정` → `완료` 두 가지만 씁니다.

| ID | 주차 | 영상 주제 | 보여 줄 장면 (15~30초) | 같이 볼 스크린샷 | 상태 | 연결 방식 | 영상 링크 |
|---|---|---|---|---|---|---|---|
| V1 | 1 | 시작 페이지 한 바퀴 | 할 일 추가 → 지역 목포로 변경 → 검색 → 다크 모드 | [01_main_light](Week01-StartPage/screenshots/01_main_light.png) · [03_weather_mokpo](Week01-StartPage/screenshots/03_weather_mokpo.png) · [05_dark_mode](Week01-StartPage/screenshots/05_dark_mode.png) · [2장 안내](#1단계--1주차-나만의-시작-홈페이지) | `촬영 예정` | (업로드 후 선택) | (업로드 후 입력) |
| V2 | 2 | 포트폴리오 스크롤 + 필터 | 메뉴 이동 → 퍼포먼스(1장)·콘텐츠(2장) 필터 → 폼 검증 | [01_hero](Week02-Portfolio/screenshots/01_hero.png) · [04_case_filter_content](Week02-Portfolio/screenshots/04_case_filter_content.png) · [05_contact_validation](Week02-Portfolio/screenshots/05_contact_validation.png) · [2장 안내](#2단계--2주차-마케팅-포트폴리오) | `촬영 예정` | (업로드 후 선택) | (업로드 후 입력) |
| V3 | 3 웹 | 숫자 실시간 인식 (웹) | 3과 7을 그리며 획마다 예측·확률 막대가 바뀌는 모습 | [web_01_initial](Week03-DigitRecognition/screenshots/web_01_initial.png) · [web_03_digit3_live](Week03-DigitRecognition/screenshots/web_03_digit3_live.png) · [web_04_digit1](Week03-DigitRecognition/screenshots/web_04_digit1.png) · [2장 안내](#3-a-웹-버전-설치-없음-먼저-권장) | `촬영 예정` | (업로드 후 선택) | (업로드 후 입력) |
| V4 | 3 데스크톱 | 데스크톱 첫 실행 | bat 더블 클릭 → MNIST 학습 진행 → 숫자 인식 → Ctrl+Z | [desktop_01_ready](Week03-DigitRecognition/screenshots/desktop_01_ready.png) · [desktop_03_digit3_result](Week03-DigitRecognition/screenshots/desktop_03_digit3_result.png) · [desktop_04_undo_stroke](Week03-DigitRecognition/screenshots/desktop_04_undo_stroke.png) · [2장 안내](#3-b-데스크톱-버전-python-필요-tkinter--numpy) | `촬영 예정` | (업로드 후 선택) | (업로드 후 입력) |
| V5 | 4 | 새로고침 후 유지 | 일정 추가 → 완료 체크 → F5 → 목록 유지, 입력 폼만 비워짐 | [02_tasks_dashboard](Week04-TodoApp/screenshots/02_tasks_dashboard.png) · [05_after_reload_persisted](Week04-TodoApp/screenshots/05_after_reload_persisted.png) · [06_clear_confirm_modal](Week04-TodoApp/screenshots/06_clear_confirm_modal.png) · [2장 안내](#4단계--4주차-할-일-관리-앱-my-tasks) | `촬영 예정` | (업로드 후 선택) | (업로드 후 입력) |
| V6 | 5 | 자동 카테고리 분류 | 「내일 회사 스케줄 확인」 입력 → 힌트 → 추천 창 → 자동 재분류 | [w05_02_smart_hint](Week05-06-SmartTodo/screenshots/w05_02_smart_hint.png) · [w05_03_suggest_dialog](Week05-06-SmartTodo/screenshots/w05_03_suggest_dialog.png) · [w05_04_reclassify_dialog](Week05-06-SmartTodo/screenshots/w05_04_reclassify_dialog.png) · [2장 안내](#5단계--5주차-자동-카테고리-분류) | `촬영 예정` | (업로드 후 선택) | (업로드 후 입력) |
| V7 | 6 | 반응형 레이아웃 | 창 폭 1440 → 1100 → 400px, 3단 → 2단 → 1단 | [w06_01_desktop_1440](Week05-06-SmartTodo/screenshots/w06_01_desktop_1440.png) · [w06_04_tablet_1100](Week05-06-SmartTodo/screenshots/w06_04_tablet_1100.png) · [w06_05_mobile_400](Week05-06-SmartTodo/screenshots/w06_05_mobile_400.png) · [2장 안내](#6단계--6주차-데스크톱-레이아웃) | `촬영 예정` | (업로드 후 선택) | (업로드 후 입력) |
| V8 | 7·8 | 퀴즈 플레이 | 정답·오답 해설 → 스피드 15초·힌트 → 결과·TOP 10 | [03_feedback_correct](Week07-08-QuizGame/screenshots/03_feedback_correct.png) · [05_speed_timer_hint](Week07-08-QuizGame/screenshots/05_speed_timer_hint.png) · [07_result_ranking](Week07-08-QuizGame/screenshots/07_result_ranking.png) · [2장 안내](#7단계--7주차-상식-퀴즈와-할루시네이션-방지) | `촬영 예정` | (업로드 후 선택) | (업로드 후 입력) |
| V9 | 8 | 커스텀 명령어 | 터미널에서 /quiz-range 1 20 → /quiz-add 한국사 medium 미리보기 → node --test | [06_category_mode_select](Week07-08-QuizGame/screenshots/06_category_mode_select.png) · [07_result_ranking](Week07-08-QuizGame/screenshots/07_result_ranking.png) · [2장 안내](#8단계--8주차-게임-확장과-커스텀-명령어) | `촬영 예정` | (업로드 후 선택) | (업로드 후 입력) |

### 영상 넣는 절차

1. **촬영** — Windows `Win + Alt + R`(Xbox Game Bar)로 브라우저 창을 녹화하거나, `Win + Shift + S` → 녹화(캡처 도구)를 씁니다. 세로형 쇼츠는 브라우저 창을 약 400px로 좁혀 찍으면 모바일 화면이 그대로 담깁니다. 소리 없이, 한 영상에 한 기능만 담습니다.
2. **형식 맞추기** — `.mp4`(H.264), 15~30초, **10MB 이하 권장**. 크면 아래처럼 줄입니다 ([ffmpeg](https://ffmpeg.org/) 필요).
   ```bash
   ffmpeg -i 원본.mp4 -t 30 -vf "scale=-2:720" -c:v libx264 -crf 28 -preset veryfast -an demo.mp4
   ```

3. **연결** — 아래 세 방식 중 하나를 고릅니다.
4. **표 갱신** — 위 표의 해당 ID 행에서 **상태**를 `완료`로, **연결 방식**을 `GitHub 업로드` / `YouTube 쇼츠` / `저장소 파일` 중 하나로, **영상 링크** 칸에 주소를 넣습니다. 나머지 위치는 아래 [완료로 바꿀 때 함께 고칠 7곳](#완료로-바꿀-때-함께-고칠-7곳)대로 같이 바꿉니다.
5. **확인** — `python tools/check_links.py`로 깨진 링크가 0개인지, `python tools/check_videos.py`로 7곳의 상태가 모두 같은지 봅니다.

| 연결 방식 | 하는 일 | 문서에 넣는 형식 | 장점 |
|---|---|---|---|
| GitHub 업로드 (권장) | GitHub 웹에서 주차 `README.md` 편집 화면을 열고 `.mp4`를 끌어다 놓기 | 자동으로 생기는 `https://github.com/user-attachments/assets/...` 주소. **한 줄에 따로 두면 README 안에서 바로 재생**되고, 표 칸 안에서는 링크로 보입니다 | 저장소 용량을 쓰지 않음 |
| YouTube 쇼츠 | 쇼츠로 올리고 공유 링크 복사 | `[▶ V1 시연 영상](https://youtube.com/shorts/영상ID)` | 길이·용량 부담이 적음 |
| 저장소 파일 | 아래 경로 규칙대로 파일을 넣고 커밋 | `[▶ V1 시연 영상](Week01-StartPage/media/demo.mp4)` 형태의 상대 경로 링크 (클릭하면 파일이 열림) | 오프라인 보관 |

**경로·이름 규칙 (저장소 파일 방식)** — 2장 각 단계 「실습 화면과 시연 영상」 표의 "저장 경로"와 같습니다.

| ID | 저장 경로 |
|---|---|
| V1 | `Week01-StartPage/media/demo.mp4` |
| V2 | `Week02-Portfolio/media/demo.mp4` |
| V3 | `Week03-DigitRecognition/media/demo-web.mp4` |
| V4 | `Week03-DigitRecognition/media/demo-desktop.mp4` |
| V5 | `Week04-TodoApp/media/demo.mp4` |
| V6 | `Week05-06-SmartTodo/media/demo-week05.mp4` |
| V7 | `Week05-06-SmartTodo/media/demo-week06.mp4` |
| V8 | `Week07-08-QuizGame/media/demo-quiz.mp4` |
| V9 | `Week07-08-QuizGame/media/demo-commands.mp4` |

- 표지 이미지가 필요하면 같은 폴더에 `demo-thumb.png`(또는 `demo-web-thumb.png`처럼 영상 이름 + `-thumb`)
- GitHub는 50MB가 넘는 파일에 경고하고 100MB가 넘는 파일은 받지 않습니다. 10MB 이하로 맞추면 안전합니다.
- `media/` 폴더는 아직 없습니다. 저장소 파일 방식을 고르면 그 주차 폴더 안에 `media/`를 새로 만들고 위 이름 그대로 넣습니다.

### 완료로 바꿀 때 함께 고칠 7곳

영상 하나를 연결하면 아래 7곳의 같은 ID를 모두 `완료`로 바꿉니다. 한 곳이라도 빠지면 `check_videos.py`가 알려 줍니다.

| # | 위치 | 고칠 내용 |
|:---:|---|---|
| 1 | 이 README [V1~V9 현황](#v1v9-현황) 표 | 상태 `완료`, 연결 방식, 영상 링크 |
| 2 | 이 README 2장 해당 단계 「실습 화면과 시연 영상」 표 | `촬영 예정` → `완료`, 저장 경로 옆에 `[▶ 영상](주소)` |
| 3 | 주차 `README.md` 맨 위 「실습 화면과 시연 영상」 표 | 2와 같게 |
| 4 | 주차 `README.md` 「시연 영상」 표 | 상태, 연결 방식, 영상 링크 (GitHub 업로드 주소는 표 아래 한 줄에도 두면 README 안에서 재생) |
| 5 | 주차 `SCREENSHOTS.md` 첫머리 표의 「시연 영상」 줄 | `촬영 예정` → `완료` |
| 6 | 루트 [SCREENSHOTS.md](SCREENSHOTS.md) 주차 표의 시연 영상 칸 | `촬영 예정` → `완료` |
| 7 | 이 README [주차별 연결 지도](#주차별-연결-지도-웹-주소--실행화면--시연-영상) | 시연 영상 칸 `촬영 예정` → `완료` |

그다음 이 README [배포 준비 현황](#배포-준비-현황-2026-12-08)의 완료 개수(`0 / 9`)도 맞춥니다.

```bash
python tools/check_videos.py   # ID별 상태·등장 위치 수(7)·media 파일 크기, 어긋나면 PROBLEM 출력
python tools/check_links.py    # 저장소 파일 방식이면 새 .mp4 경로까지 확인
```

---

## 4. 검증 결과

2026-12-07에 아래 항목을 다시 실행해 확인했습니다. 테스트와 화면 조작은 저장소 복사본에서 돌려 결과물 파일은 바뀌지 않았습니다.

| 항목 | 결과 |
|---|---|
| 3주차 `python -m pytest -q` | **50 passed** — 전처리·신경망 43개 + 데스크톱 ↔ 웹 일치 7개 (건너뛴 것 0) |
| 5·6주차 `node --test` | **9 pass** — 자동 분류, 동점·가중치, 사용자 키워드, 재분류, 필터·정렬 |
| 7·8주차 `node --test` | **6 pass** — 문제 데이터 형식, id, 분야별 개수, 정답 위치 분포, 힌트, `basis` (2026-12-07 추가) |
| **합계** | **65개 모두 통과** |
| 웹 앱 자동 조작 중 JavaScript 오류 | **0건** (1~8주차 스크린샷 시나리오 전체) |
| 3주차 데스크톱 실제 창 인식 | 숫자 3: **99.98%** · 숫자 7: **99.99%** · 구석의 작은 4: **98.46%** |
| 3주차 웹 모델 정확도 | MNIST 테스트 이미지 1만 장 기준 98.14% |
| 2주차 케이스 필터 | 퍼포먼스 3 → **1**, 콘텐츠 3 → **2**, 전체 3 → 3 (수정 전 → 수정 후, 보이는 카드 수) |
| 2주차 PRD 완료 기준 | 섹션 ID 9/9, 내부 링크 누락 0, 360px 가로 스크롤 없음 |
| 문서 링크 검사 (`tools/check_links.py`) | 1차 보완 393개 → 2차 보완 400개 → README 개편 587개 → 실습 화면·시연 영상 통합 662개 → 실습 8개 표·배포 주소 정리 687개 → 연결 지도·영상 검사 추가 740개 → 교수님용 읽는 순서·실행 결과 확인표 추가 781개, **깨진 링크 0개** |
| 시연 영상 일관성 (`tools/check_videos.py`, 2026-12-08) | V1~V9 각각 7곳에서 같은 상태(`촬영 예정`) 확인, 문제 0건 · `media/` 영상 파일 0개 |
| 5·6주차 JSON 가져오기 보안 (2026-12-08) | 가져온 JSON의 `id`가 [자동 재분류] 창에서 HTML로 해석되던 문제 수정 (`core.js`: 값은 속성으로만 넣고, 가져오는 `id`는 숫자만 허용). 조작한 JSON을 Chromium에서 가져와 재분류 창을 연 결과 **수정 전 스크립트 실행 · 수정 후 미실행, 재분류 정상**. `node --test` 9 pass 유지 |
| GitHub 푸시 점검 (2026-12-08) | `git add -A` 시 **138개 파일 전부 포함**(제외 0), `.nojekyll`·`.claude/commands` 3개·스크린샷 54장 포함, 가장 큰 파일 `model.js` 약 2MB, 비밀 정보 검색 0건 — 루트 `index.html` 추가 후 139개, `tools/check_videos.py` 추가 후 140개 |

---

## 5. 캡처 환경과 문서 출처 안내

### 스크린샷 촬영 환경 (54장, 약 6.9MB)

| 주차 | 장수 | 촬영 환경 노트 |
|---|:---:|---|
| 1 | 6 | 외부 인터넷 차단 → 날씨·뉴스는 앱의 **오프라인 대체 화면**(예시 데이터, 뉴스 사이트 바로가기). 시계는 10:30으로 고정 |
| 2 | 7 | 외부 인터넷 차단 → Google Fonts 대신 시스템 글꼴. 기능은 외부 연결 없이 동작 |
| 3 | 11 (데스크톱 6 + 웹 5) | 외부 인터넷 차단 → MNIST를 받을 수 없어 **웹 학습 가중치를 임시 복사본에서 변환**해 데스크톱 창 실행. Xvfb 가상 화면이라 제목 표시줄 없음 |
| 4 | 8 | 외부 인터넷 차단. Google Fonts 외 외부 요청이 없음을 코드로 확인 → **기능 화면은 실제와 같고 글꼴만 다름** |
| 5·6 | 13 | 〃 |
| 7·8 | 9 | 〃 |

같은 안내가 7개 `SCREENSHOTS.md`(루트 + 주차 6개) 첫머리에도 있습니다. 실시간 날씨·뉴스로 1주차를 다시 찍는 방법은 [10장](#10-스크린샷-다시-찍기와-문서-점검)에 있습니다.

### PRD와 프롬프트 기록의 출처

| 주차 | PRD 출처 | 프롬프트 기록 |
|---|---|---|
| 1 | **사후 정리** — 1주차는 PRD 없이 프롬프트로 제작, 프롬프트와 완성품 기준으로 정리 | 원문 6개 |
| 2 | **원본** — 5W1H 템플릿으로 실습 때 작성 | PRD 프롬프트 + 4단계 원문 |
| 3 | **사후 정리** — Claude Code 사용법 중심 실습, 강의 화면과 완성품 기준 | 원문 6개 |
| 4 | **복원 정리** — claude.ai에서 쓴 원본이 저장소에 없어 코드 주석·결과물로 복원 | 변환 프롬프트는 원문, **5단계 지시는 원문 미보관 → 결과물 기준 요약** |
| 5·6 | **사후 정리** — 4주차 앱 확장, 한 문장 요청과 완성품 기준 | 원문 |
| 7·8 | **복원 정리** — PRD 요청 프롬프트(원문)와 CLAUDE.md·완성품으로 복원 | 원문 |

"사후 정리"와 "복원 정리" 문서는 첫머리에 그 사실을 적어 두었습니다. 복원 정리 문서는 원본과 문장이 다를 수 있어 [F. 남은 수동 확인 사항](#f-남은-수동-확인-사항)에서 대조하도록 했습니다.

---

## 6. 문서 체계와 폴더 구조

| 주차 | README | PRD | PROMPTS | SCREENSHOTS | CLAUDE.md |
|---|:---:|:---:|:---:|:---:|:---:|
| 1 | [보기](Week01-StartPage/README.md) | [사후 정리](Week01-StartPage/PRD.md) | [6개](Week01-StartPage/PROMPTS.md) | [6장](Week01-StartPage/SCREENSHOTS.md) | [보기](Week01-StartPage/CLAUDE.md) |
| 2 | [보기](Week02-Portfolio/README.md) | [원본](Week02-Portfolio/PRD.md) | [PRD + 4단계](Week02-Portfolio/PROMPTS.md) | [7장](Week02-Portfolio/SCREENSHOTS.md) | [보기](Week02-Portfolio/CLAUDE.md) |
| 3 | [보기](Week03-DigitRecognition/README.md) | [사후 정리](Week03-DigitRecognition/PRD.md) | [6개](Week03-DigitRecognition/PROMPTS.md) | [11장](Week03-DigitRecognition/SCREENSHOTS.md) | [공통](Week03-DigitRecognition/CLAUDE.md) · [데스크톱](Week03-DigitRecognition/desktop_version/CLAUDE.md) · [웹](Week03-DigitRecognition/web_version/CLAUDE.md) |
| 4 | [보기](Week04-TodoApp/README.md) | [복원 정리](Week04-TodoApp/PRD.md) | [5단계 요약](Week04-TodoApp/PROMPTS.md) | [8장](Week04-TodoApp/SCREENSHOTS.md) | [보기](Week04-TodoApp/CLAUDE.md) |
| 5·6 | [보기](Week05-06-SmartTodo/README.md) | [사후 정리](Week05-06-SmartTodo/PRD.md) | [5·6주차](Week05-06-SmartTodo/PROMPTS.md) | [13장](Week05-06-SmartTodo/SCREENSHOTS.md) | [보기](Week05-06-SmartTodo/CLAUDE.md) |
| 7·8 | [보기](Week07-08-QuizGame/README.md) | [복원 정리](Week07-08-QuizGame/PRD.md) | [7·8주차](Week07-08-QuizGame/PROMPTS.md) | [9장](Week07-08-QuizGame/SCREENSHOTS.md) | [가이드라인](Week07-08-QuizGame/CLAUDE.md) |
| 루트 | 이 문서 | — | — | [갤러리](SCREENSHOTS.md) | [공통 규칙](CLAUDE.md) |

```
AI-Application-Practice/
├── README.md · SCREENSHOTS.md · CLAUDE.md · GITHUB_GUIDE.md
├── index.html                 GitHub Pages 루트 목록 페이지 (1~8주차 카드)
├── .gitignore · .gitattributes · .nojekyll
├── tools/                     스크린샷 캡처(Playwright · Tkinter) · 문서 링크 검사 · 시연 영상 일치 검사
├── docs/                      retrospective-week01-08.md — 1~8주차 상세 회고 (2026-12-08)
├── Week01-StartPage/          1주차  index.html (단일 파일)
├── Week02-Portfolio/          2주차  index.html · style.css
├── Week03-DigitRecognition/   3주차
│   ├── desktop_version/          Tkinter 앱 (preprocess · model · gui 모듈) + tests/
│   ├── web_version/              Canvas 웹 앱 + 학습된 가중치 model.js
│   └── tests/                    데스크톱 ↔ 웹 전처리 일치 테스트
├── Week04-TodoApp/            4주차  할 일 관리 앱 (제출 원본)
├── Week05-06-SmartTodo/       5~6주차
│   ├── core.js                   두 화면 공통 로직 (자동 분류 포함)
│   ├── week05/                   5주차 모바일 화면 + ui.js
│   ├── week06/                   6주차 데스크톱 화면 + ui.js
│   └── tests/                    자동 분류 테스트 (node --test)
└── Week07-08-QuizGame/        7~8주차  퀴즈 게임
    ├── tests/                    문제 데이터 형식·분포 테스트 (node --test)
    └── .claude/commands/         8주차 커스텀 명령어 3개

모든 WeekNN 폴더 공통: README.md · PRD.md · PROMPTS.md · SCREENSHOTS.md · CLAUDE.md · screenshots/
시연 영상을 파일로 넣을 때: WeekNN-…/media/demo*.mp4 (3장 경로 규칙, V1~V9)
```

---

## 7. 데이터 저장 방식 (채점 가이드)

이 저장소의 웹 앱은 **백엔드 서버와 데이터베이스 없이 브라우저 안에서만 동작**합니다. 회원가입·로그인이 없고, 입력한 내용이 외부로 전송되거나 다른 사용자와 공유되지 않습니다. 필요한 값은 브라우저 내장 저장소인 `localStorage`에 저장합니다.

| 앱 | 새로고침하면 | 저장 키 |
|---|---|---|
| 1주차 오늘의 할 일 | 목록 유지 | `start.*` |
| **4주차 할 일 앱** | **등록한 일정·완료 상태·정렬 순서 유지, 새 일정 입력 폼만 초기화** | `myTasks.*` |
| 5·6주차 할 일 앱 | 목록·분류 설정 유지 (두 화면이 같은 데이터 공유) | `todoApp.*` |
| 7·8주차 퀴즈 | 진행 중인 게임은 처음부터, 순위·이름은 유지 | `quizGame.*` |
| 2주차 포트폴리오 | 다크 모드 설정만 유지 | `pf.theme` |

이렇게 설계한 이유

- **사용자마다 독립적입니다.** `localStorage`는 브라우저마다 따로 있어서, 채점자 여러 명이 같은 링크를 열어도 각자 빈 상태(또는 예시 데이터)로 시작하고 서로의 입력이 섞이지 않습니다.
- **가볍게 동작합니다.** 서버·DB 설정 없이 파일을 열기만 하면 되고, GitHub Pages에서도 그대로 실행됩니다.
- **일정이 사라지지 않습니다.** 4주차 PRD의 "새로고침 후에도 데이터 유지" 요구에 따라 할 일은 저장하고, 입력 폼은 다음 일정에 이전 값이 섞이지 않도록 열 때마다 비웁니다.

> 로컬 파일(`file://`)로 연 페이지와 GitHub Pages로 연 페이지는 저장소가 서로 다릅니다. 다른 브라우저·컴퓨터에서는 처음 상태로 시작합니다. 초기화 방법은 [마무리](#마무리--테스트-실행과-데이터-초기화)에 있습니다.

---

## 8. GitHub Pages 배포와 유의 사항

### 1) 저장소를 Public으로
- GitHub Pages(무료 계정)와 채점자 열람을 위해 저장소를 **Public**으로 둡니다. Private이라면 **Settings → General → Danger Zone → Change repository visibility → Make public**.
- 공개 저장소는 누구나 볼 수 있으므로 비밀번호·API 키가 들어간 파일이 없는지 푸시 전에 확인했습니다. (`.env`, `.claude/settings.local.json`은 `.gitignore`로 제외됨)

### 2) Pages 켜기
**Settings → Pages → Source: Deploy from a branch → Branch: `main` / `/(root)` → Save** → 1~2분 뒤 [한눈에 보기](#한눈에-보기) 표의 GitHub Pages 주소로 접속합니다.

### 3) `.nojekyll`과 루트 `index.html` (둘 다 이 저장소에 포함됨)
GitHub Pages는 기본으로 Jekyll이라는 변환 도구를 거쳐 사이트를 만듭니다. 이때 `.`이나 `_`로 시작하는 파일·폴더가 빠지거나 마크다운이 다른 형태로 바뀔 수 있습니다.
저장소 루트에 **내용이 없는 `.nojekyll` 파일**을 두면 이 변환을 건너뛰고 파일을 그대로 게시합니다. 지워졌다면 다시 만듭니다.

대신 Jekyll이 꺼지면 `README.md`가 루트 페이지로 바뀌지 않으므로, 루트 주소가 404가 되지 않도록 **루트 [`index.html`](index.html)**(1~8주차 카드 목록)을 2026-12-08에 추가했습니다.
```bash
type nul > .nojekyll        # Windows 명령 프롬프트
touch .nojekyll             # macOS / Linux / Git Bash
```

### 4) Claude 아티팩트 공개 전환
1·2주차 아티팩트는 처음 만들면 **본인만 볼 수 있는 비공개** 상태라서, 링크를 그대로 제출하면 채점자가 열 수 없습니다.

1. claude.ai에서 해당 아티팩트를 엽니다.
2. **[공유]** 메뉴에서 **링크가 있는 모든 사용자**가 볼 수 있도록 바꿉니다.
3. **로그아웃한 창(시크릿 창)**에서 열리는지 확인합니다.

### 5) 그 밖에
- `.claude` 폴더는 점(.)으로 시작해 탐색기에서 숨겨질 수 있습니다. 푸시 전에 `git status`로 `Week07-08-QuizGame/.claude/commands/` 파일 3개가 포함됐는지 확인하세요.
- 3주차 학습 캐시(`mnist.npz`, 가중치 `.npz`)와 `__pycache__`, `.pytest_cache`는 `.gitignore`로 제외되며, 실행하면 다시 만들어집니다. 웹 버전의 `model.js`(약 2MB)는 서버 없는 실행에 필요해 포함합니다.
- 3주차 데스크톱 버전과 `server.py`는 Python이 필요해 GitHub Pages에서는 실행되지 않습니다.
- 폴더·파일 이름은 영문, 숫자, `-`, `_`만 사용합니다. 한글·공백이 없어 Windows 명령 프롬프트와 GitHub Pages 주소에서 경로가 깨지지 않습니다.
- 업로드 절차(주차별 커밋 명령어)는 [GITHUB_GUIDE.md](GITHUB_GUIDE.md)에 있습니다.

### 6) 푸시 전·후 체크포인트

**푸시 전** (저장소 폴더에서)

```bash
git status                                   # 새 파일·바뀐 파일 확인
git status --ignored                         # 제외되는 파일 확인 (학습 캐시·__pycache__ 정도만 나와야 함)
git ls-files .nojekyll index.html            # 두 파일이 목록에 보여야 함 (새로 추가했다면 git add 후)
git ls-files "Week07-08-QuizGame/.claude/commands"   # 명령어 파일 3개
python tools/check_links.py                  # 깨진 링크 0개
python tools/check_videos.py                 # 시연 영상 7곳 상태 일치, 문제 0건
git ls-files "*/media/*"                      # 영상을 저장소 파일로 넣었다면 목록에 보여야 함 (지금은 없음)
```

**푸시 후**
1. **Settings → Pages**에서 `main` / `/(root)` 저장 → **Actions** 탭의 *pages build and deployment*가 초록색 ✓인지 확인
2. 루트 주소와 [주차별 주소](#웹-배포-주소-github-pages)를 시크릿 창에서 하나씩 열어 확인
3. 1·2주차 Claude 아티팩트를 공개로 바꾸고 시크릿 창에서 확인
4. 복원 정리한 PRD(4, 7·8주차)를 실제 기록과 대조 ([F](#f-남은-수동-확인-사항))
5. 영상을 연결했다면 GitHub 웹의 README에서 재생되는지(업로드 방식), 링크가 열리는지(YouTube·저장소 파일 방식) 확인

---

## 9. 최종 제출 체크리스트

### A. 제출 전 확인 (제출자)
- [ ] **1·2주차 아티팩트 공개** — 아래 두 링크를 claude.ai에서 열고 **[공유] → 링크가 있는 모든 사용자**로 바꾼 뒤, 로그아웃한 창(시크릿 창)에서 열리는지 확인합니다. 비공개 상태면 채점자에게 "접근 권한 없음"이 표시됩니다.
  - 1주차: https://claude.ai/artifact/4evmxAcH7cLU5dCWqq8QWw
  - 2주차: https://claude.ai/artifact/Lkdq7n5qtsNyY6HBGiTiC1

- [ ] **GitHub Pages 활성화** — 저장소 **Settings → Pages**에서 *Source: Deploy from a branch*, *Branch: `main` / `/(root)`*가 선택되어 있고, 위쪽에 "Your site is live at https://racoon809.github.io/AI-Application-Practice/"가 보이는지 확인합니다. **Actions** 탭의 *pages build and deployment*가 초록색 ✓이면 배포 완료입니다.
- [ ] **저장소 Public** — Settings → General → Danger Zone에서 공개 여부 확인
- [ ] **숨김 폴더 포함** — GitHub 웹에서 `Week07-08-QuizGame/.claude/commands/`에 `.md` 파일 3개가 보이는지 확인
- [ ] **테스트 통과** — 아래 [D](#d-테스트-결과)의 세 명령이 모두 통과
- [ ] **스크린샷 포함** — GitHub 웹에서 각 주차 `screenshots/` 폴더와 [SCREENSHOTS.md](SCREENSHOTS.md)의 이미지가 보이는지 확인

### B. 5분 확인 경로 (채점자)
설치 없이 브라우저만으로 1~8주차를 확인할 수 있습니다.

| 순서 | 열기 | 확인할 것 |
|---|---|---|
| 1 | [1주차](https://racoon809.github.io/AI-Application-Practice/Week01-StartPage/) | 검색 → 새 탭, 지역 변경 → 날씨 갱신 |
| 2 | [2주차](https://racoon809.github.io/AI-Application-Practice/Week02-Portfolio/) | 상단 메뉴 이동, 케이스 필터 (퍼포먼스 1장 · 콘텐츠 2장) |
| 3 | [3주차 웹](https://racoon809.github.io/AI-Application-Practice/Week03-DigitRecognition/web_version/) | 숫자를 그리면 획마다 예측 갱신 |
| 4 | [4주차](https://racoon809.github.io/AI-Application-Practice/Week04-TodoApp/) | 일정 추가 → `F5` → 목록 유지, 입력 폼만 비워짐 |
| 5 | [5주차](https://racoon809.github.io/AI-Application-Practice/Week05-06-SmartTodo/week05/) | "내일 회사 스케줄 확인" + 개인 선택 → 업무 추천 창 |
| 6 | [6주차](https://racoon809.github.io/AI-Application-Practice/Week05-06-SmartTodo/week06/) | 창 폭 1440 → 1100 → 400px, 3단 → 2단 → 1단 |
| 7 | [7·8주차](https://racoon809.github.io/AI-Application-Practice/Week07-08-QuizGame/) | 스피드 퀴즈 모드, 해설 즉시 표시, TOP 10 |
| 8 | [커스텀 명령어](Week07-08-QuizGame/.claude/commands/) | 3개 명령 파일의 `$ARGUMENTS`, `$1` `$2` 사용 |

### C. 3주차 데스크톱 GUI 실행 (Windows)
1. Python 3.10 이상 설치 (설치 화면에서 **Add python.exe to PATH** 체크)
2. 탐색기에서 `Week03-DigitRecognition\desktop_version` 폴더를 엽니다.
3. **처음 한 번** `install_requirements.bat` 더블 클릭 → numpy, Pillow, pytest 설치
4. `run_digit_recognition.bat` 더블 클릭 → 창이 열리고, 첫 실행이면 MNIST(약 11MB)를 내려받아 학습합니다(약 40초). 두 번째부터는 저장된 가중치로 바로 시작합니다.
5. 흰 칸에 숫자를 그리면 `Predicted Digit`, `Confidence`, 0~9 확률 막대가 갱신됩니다. `Enter` 인식 · `Esc` 지우기 · `Ctrl+Z` 획 취소

`run_digit_recognition.bat`은 `python`이 없으면 `py -3`를 찾고, 라이브러리가 없으면 설치 배치 파일을 자동으로 부릅니다. 문제가 생기면 [TROUBLESHOOTING.md](Week03-DigitRecognition/TROUBLESHOOTING.md)를 보세요.

### D. 테스트 결과
| 위치 | 명령 | 결과 |
|---|---|---|
| `Week03-DigitRecognition` | `python -m pytest -q` | **50 passed** — 전처리·신경망 43개(tkinter 미의존 검증 1개 포함) + 데스크톱 ↔ 웹 일치 7개 |
| `Week05-06-SmartTodo` | `node --test` | **9 passed** — 자동 분류, 동점·가중치, 사용자 키워드, 재분류, 필터·정렬 |
| `Week07-08-QuizGame` | `node --test` | **6 passed** — 문제 데이터 형식·분포 (2026-12-07 추가) |

합계 65개 (2026-12-07 재실행). 데스크톱 테스트 43개는 tkinter가 설치되지 않은 Linux 환경에서도 통과하는 것을 확인했습니다. 일치 테스트 7개는 Playwright와 Chromium이 있을 때 실행되고, 없으면 자동으로 건너뜁니다. 그 밖의 검증 수치는 [4장](#4-검증-결과)에 있습니다.

### E. 데스크톱(NumPy)과 웹(JavaScript) 전처리를 함께 두는 이유
- **데스크톱**은 Python만으로 실행되는 독립 프로그램이라 NumPy·Pillow로 신경망과 전처리를 직접 구현했습니다. 가중치를 pickle 없이 `.npz`로 저장하고 scikit-learn이 필요 없습니다.
- **웹**은 설치·서버 없이 GitHub Pages에서 바로 동작해야 해서, 같은 전처리를 브라우저 Canvas와 JavaScript로 구현하고 학습된 가중치를 `model.js`로 함께 배포합니다.
- 두 구현이 어긋나면 같은 글씨를 다르게 인식하므로, [`tests/test_parity.py`](Week03-DigitRecognition/tests/test_parity.py)가 같은 획 6종(0, 1, 7, 4, 작은 0, 구석의 1)을 양쪽으로 전처리해 비교합니다.

| 검사 | 허용 기준 | 실측 최대값 |
|---|---|---|
| 28×28 입력의 무게중심 차이 | 0.5px 이하 | **0.11px** |
| 픽셀 평균 절대 차이 (0~1 범위) | 0.04 미만 | **0.016** |
| 예측 숫자 | 두 입력 모두 정답 | 6/6 일치 |

### F. 남은 수동 확인 사항
자동 테스트·자동 캡처로는 확인할 수 없어 제출자가 직접 해야 하는 항목입니다.

**제출 전에 꼭 할 것**

- [ ] **1) 1·2주차 아티팩트 공개** — [공유] → 링크가 있는 모든 사용자로 바꾸고 시크릿 창에서 열리는지 확인. 비공개로 두면 채점자가 링크를 열 수 없습니다. ([A](#a-제출-전-확인-제출자), [8장 4)](#4-claude-아티팩트-공개-전환))
- [ ] **2) GitHub 업로드와 Pages 켜기** — [GITHUB_GUIDE.md](GITHUB_GUIDE.md)대로 올리고 Pages를 켠 뒤, 루트 목록 페이지와 [B. 5분 확인 경로](#b-5분-확인-경로-채점자)의 링크가 모두 열리는지 확인 ([푸시 전·후 체크포인트](#6-푸시-전후-체크포인트))
- [ ] **3) PRD 내용 대조 (4주차, 7·8주차)** — 원본 대화가 없어 결과물 기준으로 다시 쓴 문서입니다. [4주차 PRD](Week04-TodoApp/PRD.md), [7·8주차 PRD](Week07-08-QuizGame/PRD.md)에서 실제 PRD와 다른 문장이 있으면 그 부분만 고치세요. [4주차 PROMPTS.md](Week04-TodoApp/PROMPTS.md)의 단계 요약도 함께 확인하고, claude.ai 대화 원문이 남아 있다면 붙여 넣어도 됩니다.

**시간이 되면 할 것**

- [ ] **4) 3주차 Windows 첫 실행** — `run_digit_recognition.bat`이 MNIST를 내려받아 학습하고 창이 열리는지 확인 ([C](#c-3주차-데스크톱-gui-실행-windows)). 저장소 스크린샷은 MNIST를 받을 수 없는 환경이라 웹 가중치를 변환해 찍은 것입니다.
- [ ] **5) 8주차 커스텀 명령어** — `Week07-08-QuizGame`에서 `claude` 실행 후 `/quiz-validate`, `/quiz-range 1 20`, `/quiz-add 한국사 medium` 동작 확인 (`/quiz-add` 뒤에는 `node --test`)
- [ ] **6) JSON 내보내기 → 가져오기 왕복** — 4주차와 5·6주차에서 내보낸 파일을 다시 가져와 목록이 그대로 복원되는지 확인 (파일 선택 창이 필요해 자동 캡처에서 제외)
- [ ] **7) 1주차 실시간 화면 다시 찍기** — 인터넷이 되는 PC에서 `python tools/capture_screenshots.py w1 --online`. 지금 스크린샷에는 오프라인이라는 설명이 붙어 있으므로 그대로 두어도 됩니다.
- [ ] **8) 시연 영상 촬영·연결** — [3장](#3-시연-영상)의 V1~V9를 찍어 올리고, 표의 상태를 `완료`로 바꾸고 링크를 넣기 ([7곳](#완료로-바꿀-때-함께-고칠-7곳)을 같이 고치고 `python tools/check_videos.py`로 확인)

---

## 10. 스크린샷 다시 찍기와 문서 점검

스크린샷은 손으로 찍지 않고 스크립트로 앱을 실제 조작해 만들었으므로, 화면을 고친 뒤 같은 장면을 다시 만들 수 있습니다.

| 하는 일 | 명령 (저장소 루트) | 필요 |
|---|---|---|
| 웹 앱 1~8주차 전체 | `python tools/capture_screenshots.py` | `pip install playwright` → `python -m playwright install chromium` |
| 특정 주차만 | `python tools/capture_screenshots.py w4 w7` | 〃 |
| 실시간 날씨·뉴스로 1주차 | `python tools/capture_screenshots.py w1 --online` | 인터넷 연결 |
| 3주차 데스크톱 창 | `python tools/capture_desktop_week03.py` (Linux 서버: `xvfb-run -a …`) | numpy, Pillow, tkinter |
| 문서 링크·이미지 경로 검사 | `python tools/check_links.py` | 없음 |
| 시연 영상 V1~V9 상태 일치 검사 | `python tools/check_videos.py` | 없음 |

- 웹 캡처는 기본으로 외부 요청을 막아 네트워크와 상관없이 같은 결과가 나옵니다. 그래서 글꼴은 시스템 글꼴로, 1주차 날씨·뉴스는 앱의 오프라인 대체 화면으로 찍힙니다.
- 데스크톱 캡처에서 MNIST를 내려받을 수 없으면 `--use-web-weights`로 웹 버전의 학습 가중치(`model.js`)를 임시 복사본에서 변환해 씁니다. 저장소 파일은 바뀌지 않습니다.

## 사용 도구
- Claude (claude.ai) · Claude Code
- HTML5 · CSS3 · JavaScript (프레임워크·빌드 도구 없음, 글꼴만 Google Fonts)
- Python 3.10+ · Tkinter · NumPy · Pillow · scikit-learn · pandas · pytest (3주차)
- Node.js 내장 테스트 러너 `node --test` (5·6주차, 7·8주차)
- Playwright(헤드리스 Chromium) · Xvfb — 스크린샷 자동 캡처 (`tools/`)
- 공개 API: Open-Meteo(날씨), Hacker News(기술 뉴스) — API 키 불필요

## 11. 1~8주차 회고

주차마다 **프론트엔드·UI/UX 강점 · 프로젝트를 마치며(어려웠던 점·궁금증·해결 과정·아쉬웠던 점) · 실습 가이드 · 확장 아이디어**를 정리한 전문은 [docs/retrospective-week01-08.md](docs/retrospective-week01-08.md)에 있습니다. 본문 수치는 저장소에 기록된 검증 결과(4장, 주차별 README, `desktop_version/CLAUDE.md`의 ADR)를 옮긴 것이고, 확장 아이디어는 아직 구현하지 않은 기능입니다.

| 주차 | 실습 | 핵심 회고 |
|:---:|---|---|
| 1 | 나만의 시작 홈페이지 | AI가 생성한 화면의 완성도뿐 아니라 실행 환경과 예외 상황을 고려해야 실제로 사용할 수 있는 서비스가 된다는 것을 배웠다. |
| 2 | 마케팅 포트폴리오 | 요구사항을 명확하게 정하는 것과 실제 사용자 행동에 따라 기능을 검증하는 것은 모두 필요하다. |
| 3 | 손글씨 숫자 인식 | 모델이 구현되었다는 것과 실제 입력을 정확하게 처리한다는 것은 다르며, 전처리와 모델의 한계를 함께 이해해야 한다. |
| 4 | 할 일 관리 앱 My Tasks | 프론트엔드 개발은 화면 구성뿐 아니라 데이터와 UI 상태를 일관되고 안전하게 관리하는 과정이다. |
| 5 | 자동 카테고리 분류 | 자동화는 불확실한 경우 판단을 보류하고 사용자 선택권을 존중해야 하며, 외부 데이터 검증도 중요하다. |
| 6 | 데스크톱 레이아웃 | 반응형 디자인은 화면을 축소하는 것이 아니라 사용 경험을 재설계하는 과정이며, 공통 코드 분리는 유지보수와 보안에도 도움이 된다. |
| 7 | 상식 퀴즈와 할루시네이션 방지 | AI의 자연스러운 표현은 사실의 정확성을 보장하지 않는다. 검증 기준과 독립적인 출처 확인이 필요하다. |
| 8 | 게임 확장과 커스텀 명령어 | 반복 작업을 자동화할수록 실행 범위와 검증 기준, 사용자 확인 및 복구 절차가 중요하다. |

### 종합 회고

1주차의 실행 환경과 예외 대응에서 출발하여 2주차에는 요구사항 정의와 실제 인터랙션 검증, 3주차에는 AI 모델의 입력과 한계, 4주차에는 데이터와 UI 상태 관리를 학습했다. 5주차에는 분류 기준과 사용자 통제 및 외부 입력 보안, 6주차에는 반응형 디자인과 공통 로직의 유지보수성, 7주차에는 AI 생성 콘텐츠의 신뢰성, 8주차에는 반복 작업 자동화와 변경 안전장치로 관심을 확장했다.

AI를 활용하면 구현 속도를 높일 수 있지만, 결과물의 품질을 판단하는 역할은 개발자에게 있다. 앞으로도 정상적인 화면뿐 아니라 빈 데이터, 오류, 불확실한 결과, 잘못된 외부 입력을 고려하고 실제 사용자 행동을 기준으로 검증하는 개발 역량을 기르고 싶다.
