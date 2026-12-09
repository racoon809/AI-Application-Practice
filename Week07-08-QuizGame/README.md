# 7~8주차 · 지식왕 도전 상식 퀴즈 (`Week07-08-QuizGame`)

> 제출자 서승하 (243441) · 컴퓨터공학과 3학년 · GitHub [racoon809](https://github.com/racoon809) · 제출일 2026-10-28 · [전체 목차](../README.md)

한국사 · 과학 · 지리 · 일반상식 4개 분야 **40문제**의 4지선다 퀴즈 게임입니다.
7주차에는 AI가 만든 문제의 할루시네이션을 막는 **교차 검증 가이드라인**을 `CLAUDE.md`에 저장했고,
8주차에는 게임 모드를 늘리고 문제 검증·추가를 **커스텀 명령어**로 자동화했습니다.

## 바로 실행하기
1. [`index.html`](index.html)을 더블 클릭합니다. (설치·서버 불필요, Chrome·Edge 권장)
2. 이름을 입력하고 게임 모드를 고른 뒤 **[게임 시작]**
3. 보기를 클릭하거나 키보드 `1`~`4`로 답을 고릅니다.
4. 바로 정답 여부와 해설이 나오고, **[다음 문제]**로 넘어갑니다.
5. 끝나면 점수, 정답률, 분야별 결과와 **명예의 전당 TOP 10**이 표시됩니다.

GitHub Pages: https://racoon809.github.io/AI-Application-Practice/Week07-08-QuizGame/

문서: [PRD.md](PRD.md)(요구사항) · [PROMPTS.md](PROMPTS.md)(프롬프트) · [SCREENSHOTS.md](SCREENSHOTS.md)(실행 화면 9장) · [CLAUDE.md](CLAUDE.md)(가이드라인·작업 규칙)

**실습 화면과 시연 영상**

| 대표 실습 화면 | 시연 영상 |
|:---:|:---|
| <img src="screenshots/03_feedback_correct.png" alt="퀴즈 플레이" width="280"> | **V8 · 퀴즈 플레이** — `촬영 예정`<br>장면: 정답·오답 해설 → 스피드 15초·힌트 → 결과·TOP 10<br>저장 경로: `Week07-08-QuizGame/media/demo-quiz.mp4` (15~30초, .mp4 H.264, 10MB 이하) |
| <img src="screenshots/07_result_ranking.png" alt="커스텀 명령어" width="280"> | **V9 · 커스텀 명령어** — `촬영 예정`<br>장면: 터미널에서 /quiz-range 1 20 → /quiz-add 한국사 medium 미리보기 → node --test<br>※ 명령어는 터미널에서 동작해 캡처가 없어, 왼쪽은 8주차 게임 결과 화면입니다.<br>저장 경로: `Week07-08-QuizGame/media/demo-commands.mp4` (15~30초, .mp4 H.264, 10MB 이하) |

## 교수님 실행 가이드 (단계별)

**사전 요구사항** 게임은 웹 브라우저만 있으면 됩니다. 8주차 커스텀 명령어는 Claude Code, 데이터 테스트는 Node.js 18 이상이 필요합니다.
**진입점** [`index.html`](index.html) · [GitHub Pages](https://racoon809.github.io/AI-Application-Practice/Week07-08-QuizGame/) · 명령어 [`.claude/commands/`](.claude/commands/)

**7주차 · 기본 게임**

1. `index.html`을 열고 이름을 입력한 뒤 **클래식** → **[게임 시작]**.
2. 보기를 클릭하거나 `1`~`4`를 누르면 정답/오답과 해설이 바로 나옵니다.
3. **[다음 문제]**로 넘어가며 몇 문제 풉니다.

| 1. 시작 화면 | 1. 문제 화면 | 2. 정답 해설 | 2. 오답 해설 |
|:---:|:---:|:---:|:---:|
| ![1](screenshots/01_start.png) | ![2](screenshots/02_question_classic.png) | ![3](screenshots/03_feedback_correct.png) | ![4](screenshots/04_feedback_wrong.png) |

**8주차 · 게임 확장**

4. **스피드 퀴즈** → 15초 막대가 줄어들고, **[힌트]**(`H`)를 쓰면 5점이 깎입니다.
5. **카테고리 도전** → 분야를 골라 10문제를 끝까지 풉니다.
6. 결과 화면에서 점수·정답률·분야별 결과와 TOP 10을 확인합니다.

| 4. 스피드 퀴즈 | 5. 카테고리 선택 | 6. 결과와 TOP 10 | 다크 모드 | 모바일 |
|:---:|:---:|:---:|:---:|:---:|
| ![5](screenshots/05_speed_timer_hint.png) | ![6](screenshots/06_category_mode_select.png) | ![7](screenshots/07_result_ranking.png) | ![8](screenshots/08_dark_mode_result.png) | <img src="screenshots/09_mobile_question.png" alt="모바일" width="110"> |

**8주차 · 커스텀 명령어 (Claude Code)**

7. 이 폴더에서 `claude` 실행 → `/quiz-validate` → `/quiz-range 1 20` → `/quiz-add 한국사 medium` (미리보기 확인 후 추가, 끝나면 `node --test`)
8. 테스트 (선택): 이 폴더에서 `node --test` → **6 pass**

## 게임 규칙

| 모드 | 문제 | 규칙 |
|---|---|---|
| 클래식 | 40문제 | 한국사 → 과학 → 지리 → 일반상식 순서 |
| 스피드 퀴즈 | 무작위 20문제 | 문제당 15초, 남은 초만큼 보너스, 시간 초과는 오답, 힌트(`H` 키) 사용 시 -5점 |
| 카테고리 도전 | 선택한 분야 10문제 | 한 분야 집중 |

배점: 쉬움 10점 · 보통 15점 · 어려움 20점. 순위는 브라우저 `localStorage`에 저장됩니다.

## 문제 데이터와 검증
- 문제는 [`quiz-data.js`](quiz-data.js)의 `QUIZ_DATA` 배열에 있습니다. (분야별 10문제, 쉬움 16 · 보통 16 · 어려움 8)
- 정답 위치는 ①②③④에 각각 10개씩 고르게 배치했습니다.
- 최상급 표현에는 측정 기준을 붙였습니다. 문제마다 `basis` 필드에 적용한 가이드라인을 적어 두었습니다.

| 가이드라인 | 적용 예 |
|---|---|
| 정답이 하나뿐인가? | 「1919년 4월 **상하이**에서 수립된 정부」 → 다른 임시정부와 구분 |
| 최상급 표현에 기준이 있는가? | 「**전통적 측정 기준**으로 세계에서 가장 긴 강」 → 나일강 (해설에 아마존강 논쟁 안내) |
| 시간과 범위가 명확한가? | 「**2021년 지정번호 폐지 이전** 국보 제1호」, 「**한반도**에서 가장 높은 산」 |
| 교차 검증했는가? | 논란 있는 내용은 주류 학설 기준, 해설에 근거 수치 명시 |

전체 가이드라인: [`CLAUDE.md`](CLAUDE.md) 「퀴즈 문제 교차 검증 가이드라인」

## 커스텀 명령어 사용법 (8주차)
`Week07-08-QuizGame` 폴더에서 Claude Code를 실행하면 [`.claude/commands/`](.claude/commands/)의 명령어를 쓸 수 있습니다.
```bash
cd Week07-08-QuizGame
claude
```

| 명령어 | 하는 일 | 예시 |
|---|---|---|
| `/quiz-validate [카테고리]` | 최상급·모호한 표현을 찾아 기준 명시 여부 판정 (생략 시 전체) | `/quiz-validate` · `/quiz-validate 한국사` |
| `/quiz-range <시작> <끝>` | 지정 범위의 난이도·정답 위치·카테고리 분포 분석 | `/quiz-range 1 20` |
| `/quiz-add <카테고리> <난이도>` | 가이드라인을 지킨 새 문제를 미리보기 후 추가 | `/quiz-add 한국사 medium` |

- 명령어 파일을 새로 만들거나 고친 뒤에는 `/exit`로 종료하고 `claude`로 다시 시작해야 목록에 반영됩니다. `/help`로 확인할 수 있습니다.
- `/quiz-validate`, `/quiz-range`는 분석만 하고 파일을 고치지 않습니다. `/quiz-add`는 추가하기 전에 미리보기를 보여 주고 확인을 받습니다.

| 플레이스홀더 | 의미 | 예 |
|---|---|---|
| `$ARGUMENTS` | 명령어 뒤 입력 전체 | `/quiz-validate 한국사` → `한국사` |
| `$1`, `$2` | 공백으로 나눈 첫째·둘째 인수 | `/quiz-range 1 20` → `$1=1`, `$2=20` |

명령어 위치
| 종류 | 위치 | 적용 범위 |
|---|---|---|
| 프로젝트 명령어 (이번 실습) | `.claude/commands/` | 이 폴더에서만 |
| 전역 명령어 | `~/.claude/commands/` | 모든 프로젝트 |

## 폴더 구조
```
Week07-08-QuizGame/
├── README.md                  이 문서
├── CLAUDE.md                  ★ 7주차 교차 검증 가이드라인
├── index.html                 시작 · 문제 · 결과 화면
├── style.css                  시험지 + OMR 답안지 디자인, 다크 모드
├── script.js                  ★ 8주차 게임 모드 3종, 타이머, 힌트, 순위
├── quiz-data.js               40문제 데이터
├── tests/quiz-data.test.js    문제 데이터 형식·분포 테스트 6개 (node --test)
├── PRD.md · PROMPTS.md        요구사항 · 프롬프트 기록
├── SCREENSHOTS.md · screenshots/  실행 화면
└── .claude/
    └── commands/              ★ 8주차 커스텀 명령어
        ├── quiz-validate.md
        ├── quiz-range.md
        └── quiz-add.md
```

---

## 실습 기록

7주차(PRD → 3단계 프롬프트, `/memory`로 교차 검증 가이드라인 저장, `/clear` 후 재점검)와 8주차(게임 모드 확장, 커스텀 명령어 작성)에 입력한 프롬프트 원문은 **[PROMPTS.md](PROMPTS.md)**에, 요구사항은 [PRD.md](PRD.md)에, 실행 화면은 [SCREENSHOTS.md](SCREENSHOTS.md)에 정리했습니다.

## 테스트 체크리스트
- [ ] 클래식 모드에서 네 분야 문제가 순서대로 나옴
- [ ] 정답/오답 판정과 해설이 바로 표시됨
- [ ] 스피드 퀴즈: 15초 타이머, 시간 초과 시 오답, 힌트 -5점
- [ ] 게임 종료 후 점수·정답률·분야별 결과·TOP 10 순위 표시
- [ ] Claude Code에서 `/quiz-validate`, `/quiz-range 1 20`, `/quiz-add 한국사 medium` 실행
- [ ] `node --test` → 6개 통과 (문제를 추가·수정한 뒤에도 실행)

## 시연 영상

| ID | 영상 | 보여 줄 장면 (15~30초) | 같이 볼 스크린샷 | 상태 | 연결 방식 | 영상 링크 | 파일로 넣을 때 |
|---|---|---|---|---|---|---|---|
| V8 | 퀴즈 플레이 | 정답·오답 해설 → 스피드 15초·힌트 → 결과·TOP 10 | [03_feedback_correct](screenshots/03_feedback_correct.png) · [05_speed_timer_hint](screenshots/05_speed_timer_hint.png) · [07_result_ranking](screenshots/07_result_ranking.png) | `촬영 예정` | (업로드 후 선택) | (업로드 후 입력) | `media/demo-quiz.mp4` |
| V9 | 커스텀 명령어 | 터미널에서 /quiz-range 1 20 → /quiz-add 한국사 medium 미리보기 → node --test | [06_category_mode_select](screenshots/06_category_mode_select.png) · [07_result_ranking](screenshots/07_result_ranking.png) | `촬영 예정` | (업로드 후 선택) | (업로드 후 입력) | `media/demo-commands.mp4` |

영상 넣는 절차와 연결 방식은 루트 README [3장 시연 영상](../README.md#3-시연-영상)과 같습니다. GitHub 업로드 방식은 이 파일 편집 화면에 `.mp4`(H.264, 10MB 이하 권장)를 끌어다 놓아 생기는 `https://github.com/user-attachments/assets/...` 주소를 **이 줄 아래에 한 줄로** 두면 README 안에서 바로 재생됩니다. 그다음 위 표의 상태를 `완료`로 바꾸고, 맨 위 「실습 화면과 시연 영상」 표와 루트 README 3장도 같이 고칩니다.

## 제출·수정 이력

| 구분 | 내용 |
|---|---|
| 흐름 | [5·6주차](../Week05-06-SmartTodo/) → **7주차 → 8주차(이 폴더)** — 과목 최종 과제 |
| 최초 제출 (2026-10-28) | 퀴즈 40문제 + 교차 검증 가이드라인(CLAUDE.md) + 게임 모드 3종 + 커스텀 명령어 3개 |
| 추가 실습 | **8주차가 7주차 게임의 확장판.** 스피드·카테고리 모드를 더하고, 7주차 가이드라인 점검을 명령어로 자동화 |
| 2026-12-07 수정 | `.claude/commands/quiz-add.md`에 마지막 검증 단계(`node --test`) 추가 |
| 2026-12-07 추가 | **`tests/quiz-data.test.js` 6개**, [PRD.md](PRD.md)(**복원 정리**), [PROMPTS.md](PROMPTS.md), 스크린샷 9장, 이 실행 가이드 |
