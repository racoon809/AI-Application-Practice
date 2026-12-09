# CLAUDE.md · AI-Application-Practice (저장소 루트)

국립목포대학교 「인공지능활용실습」 1~8주차 결과물 저장소입니다. 이 파일은 저장소 전체 공통 규칙이고, 각 주차 폴더의 `CLAUDE.md`가 그 폴더만의 규칙을 더합니다(계층형 CLAUDE.md). 하위 폴더 규칙이 이 파일과 다르면 하위 폴더 규칙을 따릅니다.

## 폴더 구조

```
AI-Application-Practice/
├── CLAUDE.md · README.md · SCREENSHOTS.md · GITHUB_GUIDE.md
├── index.html                 GitHub Pages 루트 목록 페이지 (1~8주차 카드, .md 링크는 GitHub 화면으로)
├── .gitignore · .gitattributes · .nojekyll       (.nojekyll: GitHub Pages가 파일을 그대로 게시)
├── tools/
│   ├── capture_screenshots.py      웹 앱 1~8주차 스크린샷 (Playwright)
│   ├── capture_desktop_week03.py   3주차 Tkinter 스크린샷 (Xvfb / 데스크톱)
│   ├── check_links.py              Markdown 상대 링크·이미지 경로 검사
│   └── check_videos.py             시연 영상 V1~V9 상태가 문서 7곳에서 같은지 검사
├── Week01-StartPage/          index.html 한 파일
├── Week02-Portfolio/          index.html · style.css
├── Week03-DigitRecognition/   desktop_version/ (Tkinter) · web_version/ (Canvas) · tests/
├── Week04-TodoApp/            index.html · style.css · script.js (4주차 제출 원본)
├── Week05-06-SmartTodo/       core.js · week05/ · week06/ · tests/
└── Week07-08-QuizGame/        index.html · script.js · quiz-data.js · tests/ · .claude/commands/
```

각 주차 폴더는 같은 문서 세트를 가집니다.

| 문서 | 내용 |
|---|---|
| `README.md` | 실행 방법, 기능, 확인 포인트 (채점자용) |
| `PRD.md` | 기획 의도·핵심 기능·요구사항·완료 기준 (원본이 없는 주차는 "사후 정리/복원 정리"로 표시) |
| `PROMPTS.md` | 실습에서 입력한 프롬프트 원문과 결과, 배운 점 |
| `SCREENSHOTS.md` + `screenshots/` | 실행 화면과 확인 포인트 |
| `CLAUDE.md` | 그 폴더에서 작업할 때의 규칙 |

## 명령어

| 하는 일 | 위치 | 명령 |
|---|---|---|
| 3주차 테스트 (50개) | `Week03-DigitRecognition` | `python -m pytest -q` (일치 테스트 7개는 Playwright·Chromium 필요, 없으면 skip) |
| 5·6주차 테스트 (9개) | `Week05-06-SmartTodo` | `node --test` |
| 7·8주차 테스트 (6개) | `Week07-08-QuizGame` | `node --test` |
| 웹 스크린샷 전체 | 루트 | `python tools/capture_screenshots.py` (주차 지정: `w1` `w2` `w3` `w4` `w5` `w6` `w7`, 실시간 API: `--online`) |
| 3주차 데스크톱 스크린샷 | 루트 | `xvfb-run -a python tools/capture_desktop_week03.py` (MNIST를 받을 수 없으면 `--use-web-weights`) |
| 문서 링크 검사 | 루트 | `python tools/check_links.py` |
| 시연 영상 상태 검사 | 루트 | `python tools/check_videos.py` |

웹 앱은 모두 `index.html`을 브라우저로 열면 실행됩니다(설치·빌드·서버 없음).

## 공통 규칙

- 폴더·파일 이름은 영문, 숫자, `-`, `_`만 사용 (Windows 명령 프롬프트와 GitHub Pages 주소에서 깨지지 않게)
- 웹 앱은 프레임워크·빌드 도구·CDN 스크립트 없이 순수 HTML·CSS·JavaScript, `file://`로 열어도 동작해야 함
- 사용자 입력·외부 데이터는 `textContent`/`value`로만 출력 (`innerHTML` 금지)
- `localStorage` 키는 주차별 접두사만 사용: `start.*`(1) · `pf.theme`(2) · `myTasks.*`(4) · `todoApp.*`(5·6) · `quizGame.*`(7·8)
- 비밀번호·API 키·`.env`·`.claude/settings.local.json`은 커밋하지 않음 (공개 저장소)
- 주차 폴더를 추가·이동하면 루트 `index.html`의 카드와 README 「웹 배포 주소」 표도 함께 고칠 것
- 문서 안 링크는 상대 경로로 쓰고, 바꾼 뒤 `python tools/check_links.py`로 확인
- 시연 영상(V1~V9) 상태를 바꿀 때는 루트 README 3장 「완료로 바꿀 때 함께 고칠 7곳」을 모두 고치고 `python tools/check_videos.py`로 확인. 영상 파일은 `WeekNN-…/media/` 아래, 10MB 이하
- 화면이 바뀌면 해당 주차 `screenshots/`를 다시 찍고 `SCREENSHOTS.md` 설명을 맞출 것. 이미지 파일 이름은 루트 `README.md`·`SCREENSHOTS.md`에서도 링크하므로 바꾸지 않음
- 기능·명령·구조가 바뀌면 해당 폴더의 `CLAUDE.md`, `README.md`와 루트 `README.md`의 표를 함께 고침
- 사용자에게 보이는 문서는 한국어, 코드 주석은 각 주차 규칙을 따름 (3주차는 영어)

## 에이전트·커맨드

- 프로젝트 커스텀 명령어는 `Week07-08-QuizGame/.claude/commands/`에만 있음 (`/quiz-validate`, `/quiz-range`, `/quiz-add`). 해당 폴더에서 `claude`를 실행해야 목록에 나타남
- 분석용 명령어(`/quiz-validate`, `/quiz-range`)는 파일을 고치지 않고, 파일을 고치는 명령어(`/quiz-add`)는 미리보기 후 확인을 받고 마지막에 `node --test`로 검증
- 서브에이전트(`.claude/agents/`)는 이 저장소에서 사용하지 않음
