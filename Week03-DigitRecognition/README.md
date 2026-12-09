# 3주차 · 손글씨 숫자 인식 프로그램 (`Week03-DigitRecognition`)

> 제출자 서승하 (243441) · 컴퓨터공학과 3학년 · GitHub [racoon809](https://github.com/racoon809) · 제출일 2026-10-28 · [전체 목차](../README.md)

마우스로 그린 0~9 숫자를 신경망이 인식해 **예측 숫자, 신뢰도, 0~9별 확률 막대**를 보여 주는 프로그램입니다.
MNIST 데이터세트(28×28 흑백 손글씨 숫자 7만 장)로 학습한 784 → 128 → 10 신경망을 쓰며, Claude Code로 **데스크톱 버전**과 **웹 버전**을 나누어 만들었습니다.

**실습 화면과 시연 영상**

| 대표 실습 화면 | 시연 영상 |
|:---:|:---|
| <img src="screenshots/web_03_digit3_live.png" alt="숫자 실시간 인식 (웹)" width="280"> | **V3 · 숫자 실시간 인식 (웹)** — `촬영 예정`<br>장면: 3과 7을 그리며 획마다 예측·확률 막대가 바뀌는 모습<br>저장 경로: `Week03-DigitRecognition/media/demo-web.mp4` (15~30초, .mp4 H.264, 10MB 이하) |
| <img src="screenshots/desktop_03_digit3_result.png" alt="데스크톱 첫 실행" width="180"> | **V4 · 데스크톱 첫 실행** — `촬영 예정`<br>장면: bat 더블 클릭 → MNIST 학습 진행 → 숫자 인식 → Ctrl+Z<br>저장 경로: `Week03-DigitRecognition/media/demo-desktop.mp4` (15~30초, .mp4 H.264, 10MB 이하) |

문서: [PRD.md](PRD.md)(요구사항) · [PROMPTS.md](PROMPTS.md)(프롬프트) · [SCREENSHOTS.md](SCREENSHOTS.md)(실행 화면 11장) · [CLAUDE.md](CLAUDE.md)(작업 규칙) · [TROUBLESHOOTING.md](TROUBLESHOOTING.md)(문제 해결)

## 교수님 실행 가이드 (단계별)

**사전 요구사항** 웹 버전은 브라우저만 있으면 됩니다. 데스크톱 버전은 Windows + Python 3.10 이상(설치할 때 **Add python.exe to PATH** 체크)과, 처음 실행할 때 MNIST(약 11MB)를 받을 인터넷 연결이 필요합니다.
**진입점** 웹 [`web_version/index.html`](web_version/index.html) · [GitHub Pages](https://racoon809.github.io/AI-Application-Practice/Week03-DigitRecognition/web_version/) / 데스크톱 [`desktop_version/run_digit_recognition.bat`](desktop_version/run_digit_recognition.bat)

**A. 웹 버전 (먼저 권장, 설치 없음)**

1. `web_version/index.html`을 더블 클릭합니다. 하단에 `MNIST test accuracy: 98.14%`가 보이면 준비 완료입니다.
2. 아무것도 그리지 않고 **[Recognize]** → 안내 문구가 나옵니다.
3. 흰 캔버스에 숫자를 그립니다. 획마다 예측 숫자·신뢰도·확률 막대가 바뀝니다.
4. **[Clear]**(`Esc`)로 지우고 다른 숫자를 그려 봅니다.

| 1. 첫 화면 | 2. 빈 캔버스 | 3. 숫자 3 | 4. 숫자 1 |
|:---:|:---:|:---:|:---:|
| ![웹 1](screenshots/web_01_initial.png) | ![웹 2](screenshots/web_02_empty_warning.png) | ![웹 3](screenshots/web_03_digit3_live.png) | ![웹 4](screenshots/web_04_digit1.png) |

모바일 화면: <img src="screenshots/web_05_mobile_digit7.png" alt="모바일 7" width="140">

**B. 데스크톱 버전 (Python)**

1. `desktop_version` 폴더에서 **처음 한 번** `install_requirements.bat`을 더블 클릭합니다.
2. `run_digit_recognition.bat`을 더블 클릭합니다. 첫 실행이면 MNIST를 받아 학습합니다(약 40초, 진행 상황이 창에 표시됨).
3. 안내 문구가 `Draw a digit and click 'Recognize'`로 바뀌면 숫자를 그립니다.
4. `Ctrl+Z`로 마지막 획을 지우면 남은 획으로 다시 예측합니다. `Enter` 인식, `Esc` 지우기.
5. 작게, 구석에 그려도 인식되는지 봅니다.

| 2. 준비 완료 | 3. 숫자 3 (99.98%) | 4. Undo 후 재예측 |
|:---:|:---:|:---:|
| <img src="screenshots/desktop_01_ready.png" alt="준비" width="190"> | <img src="screenshots/desktop_03_digit3_result.png" alt="3" width="190"> | <img src="screenshots/desktop_04_undo_stroke.png" alt="Undo" width="190"> |
| **빈 화면 경고** | **숫자 7 (99.99%)** | **5. 작은 4 (98.46%)** |
| <img src="screenshots/desktop_02_empty_warning.png" alt="경고" width="190"> | <img src="screenshots/desktop_05_digit7_result.png" alt="7" width="190"> | <img src="screenshots/desktop_06_small_digit4.png" alt="작은 4" width="190"> |

> 데스크톱 스크린샷은 MNIST를 받을 수 없는 환경에서 찍어, **웹 버전의 학습 가중치(`model.js`)를 임시 복사본에서 데스크톱 형식으로 변환해** 실행했습니다. 저장소 파일은 그대로입니다. 실행이 안 되면 [TROUBLESHOOTING.md](TROUBLESHOOTING.md)를 보세요.

**C. 테스트 (선택)** `Week03-DigitRecognition` 폴더에서 `pip install -r requirements.txt` → `python -m pytest -q` → **50 passed** (일치 테스트 7개는 Playwright·Chromium이 있을 때 실행)

## 폴더 구조

```
Week03-DigitRecognition/
├── README.md                        이 문서
├── CLAUDE.md                        공통 규칙 (/init 생성 + # 으로 추가한 규칙)
├── PRD.md · PROMPTS.md              요구사항 · 사용한 프롬프트
├── SCREENSHOTS.md · screenshots/    실행 화면 (desktop_*.png, web_*.png)
├── TROUBLESHOOTING.md               실행 문제 해결
├── requirements.txt                 두 버전 공통 라이브러리
├── pytest.ini                       테스트 두 폴더를 한 번에 실행
├── .gitignore                       학습 캐시 제외
├── tests/test_parity.py             데스크톱 ↔ 웹 전처리 일치 테스트
├── desktop_version/
│   ├── CLAUDE.md                    데스크톱 전용 규칙 (ADR 12개)
│   ├── digit_recognition.py         실행 진입점 (옵션 처리 → 창 열기)
│   ├── preprocess.py                획 → 28×28 입력 (순수 함수, tkinter 없음)
│   ├── model.py                     MNIST 캐시 · NumPy 신경망 · 학습
│   ├── gui.py                       Tkinter 창 · 그리기 패드 · 확률 차트
│   ├── run_digit_recognition.bat    ▶ 더블 클릭 실행
│   ├── install_requirements.bat     라이브러리 설치 (numpy, pillow, pytest)
│   ├── requirements.txt
│   └── tests/test_preprocess.py     전처리·신경망 테스트 43개
└── web_version/
    ├── CLAUDE.md                    웹 전용 규칙
    ├── index.html · style.css · app.js   Canvas 그리기, 전처리, 예측
    ├── model.js                     학습된 가중치 (서버 없이 실행 가능)
    ├── server.py                    로컬 서버 + 모델 학습 (scikit-learn)
    ├── run_web_server.bat           ▶ 더블 클릭 → http://localhost:8000
    └── requirements.txt
```

| 버전 | 기술 | 모델 |
|---|---|---|
| 데스크톱 | Python Tkinter, NumPy, Pillow | NumPy로 직접 구현한 MLP, 가중치를 `mnist_mlp_weights.npz`로 저장 |
| 웹 | HTML5 Canvas, JavaScript, Python `http.server` | scikit-learn `MLPClassifier`로 학습해 `model.js`로 내보냄 (테스트 정확도 98.14%) |

**두 방식을 함께 쓰는 이유:** 데스크톱은 NumPy·Pillow만으로 실행되도록 신경망을 직접 구현했고, 웹은 설치·서버 없이 브라우저(GitHub Pages)에서 바로 예측하도록 scikit-learn으로 학습한 가중치를 `model.js`로 내보냈습니다. 두 버전이 신경망에 넣는 28×28 입력이 같은지는 `tests/test_parity.py`가 확인합니다.

## 실행 환경
- Windows 10/11
- Python **3.10 이상** — 설치할 때 **Add python.exe to PATH** 체크 (Tkinter는 Python에 기본 포함)
- 처음 실행할 때 인터넷 연결 필요 (MNIST 데이터 다운로드)

```bat
python --version
```

## 데스크톱 버전 실행

### 방법 1 · 배치 파일 더블 클릭
1. `desktop_version` 폴더를 탐색기에서 엽니다.
2. **처음 한 번** `install_requirements.bat`을 더블 클릭해 라이브러리를 설치합니다.
3. `run_digit_recognition.bat`을 더블 클릭합니다.
4. 처음 실행하면 MNIST를 내려받아 `mnist.npz`로 저장하고 모델을 학습합니다. 진행 상황이 창에 표시되며, 끝나면 바로 그릴 수 있습니다. 두 번째부터는 저장된 가중치를 써서 바로 열립니다.

`run_digit_recognition.bat`이 알아서 해 주는 일

- 실행 위치와 상관없이 배치 파일이 있는 폴더로 이동 (`cd /d "%~dp0"`)
- `python`이 없으면 `py -3`를 찾아 사용, 둘 다 없으면 설치 안내 후 멈춤
- numpy·Pillow가 없으면 `install_requirements.bat`을 자동 호출
- 오류로 끝나면 창이 바로 닫히지 않게 `pause`

### 방법 2 · 명령어
```bat
cd Week03-DigitRecognition
pip install -r requirements.txt
cd desktop_version
python digit_recognition.py
```
| 옵션 | 설명 |
|---|---|
| `python digit_recognition.py --retrain` | 저장된 가중치를 무시하고 새로 학습 |
| `python digit_recognition.py --epochs 15` | 학습 횟수 변경 (기본 10) |
| `python -m pytest -q` | 전처리·신경망 테스트 43개 (tkinter가 없는 환경에서도 실행됨) |

### 사용법
- 흰 상자에 마우스로 숫자를 그리면 획을 그을 때마다 예측이 갱신됩니다.
- **[Recognize]** 또는 `Enter`: 인식 · **[Clear]** 또는 `Esc`: 지우기 · `Ctrl + Z`: 마지막 획 취소

## 웹 버전 실행

| 방법 | 실행 | 설명 |
|---|---|---|
| ① 서버 없이 | `web_version/index.html` 더블 클릭 | `model.js`에 저장된 가중치로 바로 예측. 설치 불필요, GitHub Pages에서도 동작 (https://racoon809.github.io/AI-Application-Practice/Week03-DigitRecognition/web_version/) |
| ② 배치 파일 | `web_version/run_web_server.bat` 더블 클릭 | numpy·scikit-learn·pandas가 없으면 자동 설치 → 서버 시작 → 브라우저가 `http://localhost:8000`을 자동으로 엶 |
| ③ 명령어 | 아래 참고 | 포트 변경 등 옵션 사용 |
| ④ 정적 서버 | `python -m http.server 8000` | 라이브러리 설치 없이 `http://localhost:8000` 에서 `model.js` 로 예측 |

```bat
cd Week03-DigitRecognition\web_version
python -m pip install -r requirements.txt
python server.py
```
| 옵션 | 뜻 |
|---|---|
| `python server.py --port 5000` | 다른 포트 사용 (8000이 사용 중이면 8001, 8002…를 자동으로 찾음) |
| `python server.py --no-browser` | 브라우저 자동 열기 끄기 |
| `python server.py --retrain` | `model.js`를 무시하고 새로 학습 |

서버는 터미널 창을 닫거나 `Ctrl + C`로 종료합니다.

> `run_web_server.bat`이 실행되지 않으면 [TROUBLESHOOTING.md](TROUBLESHOOTING.md)를 단계별로 확인하세요. (Python PATH, 라이브러리 설치, 포트 충돌, 수동 실행)
> `app.js`는 `/api/status`가 없는 정적 서버(`python -m http.server`, GitHub Pages)에서 자동으로 `model.js`를 쓰도록 2026-10-28에 수정했습니다.

## 테스트

`Week03-DigitRecognition` 폴더에서 한 번에 실행합니다.
```bat
python -m pytest -q
```
| 테스트 | 개수 | 확인 내용 |
|---|---|---|
| `desktop_version/tests/test_preprocess.py` | 43 | 색 반전, 크롭, 20×20 정규화, 무게중심 정렬, 빈 캔버스, softmax, 가중치 저장·복원, **tkinter 없이 import 가능** |
| `tests/test_parity.py` | 7 | 같은 획을 Python(`preprocess.py`)과 헤드리스 Chromium(`app.js`)으로 전처리해 비교: 무게중심 차이 0.5px 이하, 평균 픽셀 차이 0.04 미만, 6개 숫자 모두 정답 예측 |

`test_parity.py`는 Playwright와 Chromium이 필요합니다. 설치되어 있지 않으면 자동으로 건너뜁니다(skip).
```bat
pip install playwright
python -m playwright install chromium
```
실측값: 무게중심 차이 최대 0.11px, 평균 픽셀 차이 최대 0.016

## 라이브러리 (`requirements.txt`)

| 파일 | 내용 | 용도 |
|---|---|---|
| `requirements.txt` (루트) | numpy, pillow, scikit-learn, pandas, pytest | 두 버전 전체 |
| `desktop_version/requirements.txt` | numpy, pillow, pytest | 데스크톱만 |
| `web_version/requirements.txt` | numpy, scikit-learn, pandas | 웹 서버만 |

```bat
pip install -r requirements.txt
```
여러 프로젝트의 라이브러리가 섞이지 않게 가상 환경을 써도 됩니다.
```bat
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```
(`venv/`는 루트 `.gitignore`로 제외됩니다.)

## 실습 과정 (사용한 프롬프트)

강의 순서대로 입력한 프롬프트 6개(코드 생성 → 탐색기 실행 → `/init` → `#` 메모리 → 웹/데스크톱 분리 → 브라우저 실행)와 각 단계의 결과는 **[PROMPTS.md](PROMPTS.md)**에 있습니다. 요구사항은 [PRD.md](PRD.md), 실행 화면은 [SCREENSHOTS.md](SCREENSHOTS.md)에 정리했습니다.

- 루트 `CLAUDE.md`에는 공통 규칙, 각 버전 폴더의 `CLAUDE.md`에는 버전별 규칙을 둔 **계층적 구조**입니다.
- `#` 규칙에 따라 모든 파일 머리에 작성·수정 날짜와 시간이 주석으로 들어 있습니다.

## Git에서 제외되는 파일
`Week03-DigitRecognition/.gitignore`가 실행 중에 만들어지는 파일을 제외합니다. 지워져도 다시 실행하면 새로 만들어집니다.

- `desktop_version/mnist.npz` (내려받은 데이터), `desktop_version/mnist_mlp_weights.npz` (학습된 가중치)
- `.pytest_cache/`, `__pycache__/`, `web_version/model.js.tmp`

`web_version/model.js`(약 2MB)는 서버 없이 `index.html`을 열 때 필요하므로 **저장소에 포함**합니다.

## 자주 생기는 문제
| 증상 | 해결 |
|---|---|
| `Python was not found` | Python 설치 시 **Add python.exe to PATH** 체크 후 재설치 |
| 데이터 다운로드 실패 | 인터넷 연결 확인 후 다시 실행 (한 번 받으면 `mnist.npz`로 저장됨) |
| `localhost:8000`이 이미 사용 중 | `python server.py --port 5000` |
| 배치 파일 창이 바로 닫힘 | 명령 프롬프트에서 `.bat` 파일 이름을 직접 입력해 오류 메시지 확인 |
| 한글 경로 오류 | `C:\AI-Application-Practice\Week03-DigitRecognition`처럼 영문 경로로 옮겨 실행 |

## 시연 영상

| ID | 영상 | 보여 줄 장면 (15~30초) | 같이 볼 스크린샷 | 상태 | 연결 방식 | 영상 링크 | 파일로 넣을 때 |
|---|---|---|---|---|---|---|---|
| V3 | 숫자 실시간 인식 (웹) | 3과 7을 그리며 획마다 예측·확률 막대가 바뀌는 모습 | [web_01_initial](screenshots/web_01_initial.png) · [web_03_digit3_live](screenshots/web_03_digit3_live.png) · [web_04_digit1](screenshots/web_04_digit1.png) | `촬영 예정` | (업로드 후 선택) | (업로드 후 입력) | `media/demo-web.mp4` |
| V4 | 데스크톱 첫 실행 | bat 더블 클릭 → MNIST 학습 진행 → 숫자 인식 → Ctrl+Z | [desktop_01_ready](screenshots/desktop_01_ready.png) · [desktop_03_digit3_result](screenshots/desktop_03_digit3_result.png) · [desktop_04_undo_stroke](screenshots/desktop_04_undo_stroke.png) | `촬영 예정` | (업로드 후 선택) | (업로드 후 입력) | `media/demo-desktop.mp4` |

영상 넣는 절차와 연결 방식은 루트 README [3장 시연 영상](../README.md#3-시연-영상)과 같습니다. GitHub 업로드 방식은 이 파일 편집 화면에 `.mp4`(H.264, 10MB 이하 권장)를 끌어다 놓아 생기는 `https://github.com/user-attachments/assets/...` 주소를 **이 줄 아래에 한 줄로** 두면 README 안에서 바로 재생됩니다. 그다음 위 표의 상태를 `완료`로 바꾸고, 맨 위 「실습 화면과 시연 영상」 표와 루트 README 3장도 같이 고칩니다.

## 제출·수정 이력

| 구분 | 내용 |
|---|---|
| 흐름 | [2주차](../Week02-Portfolio/) → **3주차(이 폴더)** → [4주차 투두 앱](../Week04-TodoApp/) |
| 최초 제출 (2026-10-28) | 데스크톱·웹 두 버전. 강의 실습 뒤 제출 전에 데스크톱 코드 모듈 분리, 웹 `model.js` 내보내기, 일치 테스트 추가 ([PROMPTS.md](PROMPTS.md) 「실습 이후 정리」) |
| 추가 실습 | 없음 (단독 실습) |
| 2026-12-07 수정 | 없음 (코드 변경 없음), [CLAUDE.md](CLAUDE.md)에 문서·캡처 명령 반영 |
| 2026-12-07 추가 | [PRD.md](PRD.md)(사후 정리), [PROMPTS.md](PROMPTS.md), 스크린샷 11장, 데스크톱 캡처 도구(`../tools/capture_desktop_week03.py`), 이 실행 가이드 |
