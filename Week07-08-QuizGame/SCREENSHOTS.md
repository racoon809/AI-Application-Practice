[← 5~6주차 스마트 할 일](../Week05-06-SmartTodo/SCREENSHOTS.md) · [전체 갤러리](../SCREENSHOTS.md)

# 7~8주차 · 지식왕 도전 상식 퀴즈 실행 화면

한국사·과학·지리·일반상식 40문제의 4지선다 퀴즈입니다. 7주차에는 교차 검증 가이드라인으로 문제를 점검했고, 8주차에는 게임 모드 3종과 커스텀 명령어를 더했습니다.

| 항목 | 내용 |
|---|---|
| 분류 | 웹 앱 + Claude Code 커스텀 명령어 |
| 실행 | `index.html` 더블 클릭 · [GitHub Pages](https://racoon809.github.io/AI-Application-Practice/Week07-08-QuizGame/) |
| 기술 | HTML, CSS, JavaScript, `<dialog>`, localStorage, `node --test` |
| 자세한 설명 | [README.md](README.md) · [PRD.md](PRD.md) · [PROMPTS.md](PROMPTS.md) · [CLAUDE.md](CLAUDE.md) |
| 시연 영상 | V8 퀴즈 플레이 `촬영 예정` · V9 커스텀 명령어 `촬영 예정` — [README 「시연 영상」](README.md#시연-영상)에서 장면·연결 방법 확인 |

> **촬영 조건** 2026-12-07, Playwright(Chromium) 1280×800. 정답·오답 화면은 `quiz-data.js`의 정답 번호를 읽어 일부러 맞히거나 틀리게 골랐습니다. 순위표의 이름(지리박사, 오리너구리)은 캡처용으로 입력한 값입니다.
> **네트워크** 캡처 환경은 외부 인터넷이 막혀 있었습니다. 이 주차는 서버 없이 브라우저 안에서만 동작하므로 기능 화면은 실제와 같고, 차이는 Google Fonts 대신 시스템 글꼴로 표시되는 점뿐입니다.

## 7주차 · 기본 게임

### 1. 시작 화면

이름 입력, 게임 모드 선택, 명예의 전당 TOP 10이 한 화면에 있습니다.

![시작 화면](screenshots/01_start.png)

### 2. 문제 화면 (클래식)

카테고리·난이도·배점 배지, 진행 `1 / 40`, 현재 점수. 보기는 클릭하거나 키보드 `1`~`4`로 고릅니다.

![문제 화면](screenshots/02_question_classic.png)

### 3. 정답 피드백

정답이면 `+10점`과 해설이 바로 나옵니다.

![정답](screenshots/03_feedback_correct.png)

### 4. 오답 피드백

고른 보기는 빨간색, 정답 보기는 초록색으로 표시되고 해설에 근거가 적혀 있습니다.

![오답](screenshots/04_feedback_wrong.png)

## 8주차 · 게임 확장

### 5. 스피드 퀴즈 — 15초 타이머와 힌트

무작위 20문제, 문제당 15초. 상단 막대가 줄어들고, 힌트(`H`)를 쓰면 5점이 깎입니다. 화면의 문제(「**해발고도 기준으로** 한반도에서 가장 높은 산은?」)처럼 최상급 표현에는 측정 기준이 붙어 있습니다.

![스피드 퀴즈](screenshots/05_speed_timer_hint.png)

### 6. 카테고리 도전 — 분야 선택

[카테고리 도전]을 고르면 분야 선택 상자가 나타납니다.

![카테고리 도전 선택](screenshots/06_category_mode_select.png)

### 7. 결과 화면과 순위

지리 10문제를 7개 맞힌 결과입니다. 점수·정답률·분야별 결과와 TOP 10 순위표(방금 기록 강조)가 표시됩니다.

![결과와 순위](screenshots/07_result_ranking.png)

### 8. 다크 모드

![다크 모드 결과](screenshots/08_dark_mode_result.png)

### 9. 모바일 (390px)

<img src="screenshots/09_mobile_question.png" alt="모바일 문제 화면" width="300">

## 8주차 · 커스텀 명령어

`/quiz-validate`, `/quiz-range`, `/quiz-add`는 터미널의 Claude Code 안에서 실행되는 명령어라 이 자동 캡처에는 포함하지 않았습니다. 명령어 파일은 [`.claude/commands/`](.claude/commands/)에 있고, 사용법은 [README.md](README.md#커스텀-명령어-사용법-8주차)에 있습니다.

명령어로 문제를 추가·수정한 뒤에는 형식 테스트로 데이터를 확인할 수 있습니다.

```bash
cd Week07-08-QuizGame
node --test      # tests/quiz-data.test.js — 형식, id, 카테고리별 개수, 정답 위치 분포, 힌트, basis
```
