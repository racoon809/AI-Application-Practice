# 3주차 프롬프트 기록 · 손글씨 숫자 인식

> 도구: Claude Code (Windows 명령 프롬프트) · 결과물: [`desktop_version/`](desktop_version/) · [`web_version/`](web_version/) · 요구사항: [PRD.md](PRD.md) · 실행 화면: [SCREENSHOTS.md](SCREENSHOTS.md)

## 진행 흐름

| # | 배운 기능 | 입력 | 결과 |
|---|---|---|---|
| 1 | 자연어로 코드 생성·실행 | 프롬프트 ① | Tkinter 그리기 창 + MNIST 학습 신경망 |
| 2 | 실행 편의 | 프롬프트 ② | `run_digit_recognition.bat`, `install_requirements.bat` |
| 3 | 프로젝트 메모리 생성 | `/init` | `CLAUDE.md` (프로젝트 개요·명령어·구조) |
| 4 | 메모리 규칙 추가 | `#` 프롬프트 ④ | 모든 파일 머리에 Created/Updated 날짜·시간 주석 |
| 5 | 계층형 CLAUDE.md | 프롬프트 ⑤ | `desktop_version/`, `web_version/` 폴더와 각 폴더의 `CLAUDE.md` |
| 6 | 웹 실행 | 프롬프트 ⑥ | `server.py` 실행 → `http://localhost:8000` |

## 원문

① 코드 생성
```text
손글씨로 숫자를 입력하면 이것을 인식하는 코드를 만들어서 실행해 줘. 모든 코드와 주석을 영어로 작성해 줘.
```

② 탐색기에서 실행
```text
숫자 인식 프로그램을 윈도우 탐색기에서 클릭해서 실행할 수 있게 해 줘.
```

③ 프로젝트 메모리 초기화
```text
/init
```

④ 메모리 규칙 추가 (`#`으로 시작하면 CLAUDE.md에 저장)
```text
# 앞으로 만드는 모든 파일은 날짜와 시간을 주석으로 표시해 줘.
```

⑤ 웹 / 데스크톱 분리
```text
손글씨 인식 프로그램을 웹 버전과 데스크톱 버전으로 나누어 개발하고 싶어. web_version과 desktop_version 폴더를 만들고, 각 폴더에 해당하는 CLAUDE.md 파일도 생성해 줘.
```

⑥ 웹 버전 실행
```text
웹 버전 프로그램을 브라우저에서 실행해 줘.
```

## 실습 이후 정리 (제출 전)

강의 실습 뒤 제출 전까지 다음을 정리했습니다. 각 파일의 `Updated` 주석과 [`desktop_version/CLAUDE.md`](desktop_version/CLAUDE.md)의 ADR에 이유가 남아 있습니다.

- 데스크톱 코드를 `preprocess.py` · `model.py` · `gui.py` · `digit_recognition.py`로 분리하고 tkinter 없이 도는 테스트 43개 추가
- 웹 버전을 서버 없이 열 수 있도록 학습 가중치를 `model.js`로 내보냄
- 두 버전의 전처리가 같은 28×28 입력을 만드는지 확인하는 `tests/test_parity.py` 추가
- 폴더 이름을 `Week03-DigitRecognition`으로 통일

## 배운 점

- `/init`으로 만든 CLAUDE.md에 `#` 규칙을 더하면 대화를 새로 시작해도 같은 규칙(날짜 주석)이 계속 적용됩니다.
- 폴더마다 CLAUDE.md를 두면 루트에는 공통 규칙, 하위 폴더에는 그 버전만의 규칙(스레드 처리, API 등)을 나눠 둘 수 있습니다.
- 두 버전을 따로 만들면 전처리가 조금씩 달라지기 쉬워서, 같은 입력을 비교하는 테스트로 묶어 두었습니다.
