[← 2주차 마케팅 포트폴리오](../Week02-Portfolio/SCREENSHOTS.md) · [전체 갤러리](../SCREENSHOTS.md) · [다음: 4주차 할 일 관리 앱 →](../Week04-TodoApp/SCREENSHOTS.md)

# 3주차 · 손글씨 숫자 인식 실행 화면

마우스로 그린 0~9 숫자를 MNIST로 학습한 신경망(784→128→10)이 인식합니다. 데스크톱(Tkinter)과 웹(Canvas) 두 버전이 있습니다.

| 항목 | 내용 |
|---|---|
| 분류 | Python 데스크톱 앱 + 웹 앱 |
| 실행 | 데스크톱 `desktop_version/run_digit_recognition.bat` · 웹 `web_version/index.html` 또는 [GitHub Pages](https://racoon809.github.io/AI-Application-Practice/Week03-DigitRecognition/web_version/) |
| 기술 | Python, Tkinter, NumPy, Pillow / HTML5 Canvas, JavaScript, scikit-learn(학습) |
| 자세한 설명 | [README.md](README.md) · [PRD.md](PRD.md) · [PROMPTS.md](PROMPTS.md) · [TROUBLESHOOTING.md](TROUBLESHOOTING.md) |
| 시연 영상 | V3 숫자 실시간 인식 (웹) `촬영 예정` · V4 데스크톱 첫 실행 `촬영 예정` — [README 「시연 영상」](README.md#시연-영상)에서 장면·연결 방법 확인 |

> **촬영 조건** 2026-12-07 · 캡처 환경은 **외부 인터넷이 막혀 있었습니다** (아래 MNIST 항목 참고).
> - **데스크톱**: Linux + Xvfb(가상 화면)에서 실제 `RecognizerWindow`를 띄우고 마우스 이벤트로 획을 그려 캡처했습니다(`tools/capture_desktop_week03.py`). 가상 화면에는 창 관리자가 없어 **제목 표시줄 없이 창 내용만** 찍혔고, Arial 대신 시스템 글꼴이 쓰였습니다.
> - 캡처 환경에서 MNIST 다운로드가 막혀 있어, **웹 버전에 포함된 학습 가중치(`model.js`, 같은 784-128-10 구조, 테스트 정확도 98.14%)를 데스크톱 `.npz` 형식으로 바꿔** 임시 복사본에서 실행했습니다. 저장소 파일은 바꾸지 않았습니다. Windows에서 처음 실행하면 MNIST를 내려받아 직접 학습한 가중치를 씁니다.
> - **웹**: Playwright(Chromium) 1280×800, `file://`로 열어 `model.js`로 예측한 화면입니다.

## 데스크톱 버전 (Tkinter)

| 준비 완료 | 빈 화면에서 Recognize |
|:---:|:---:|
| ![준비 완료](screenshots/desktop_01_ready.png) | ![빈 화면 경고](screenshots/desktop_02_empty_warning.png) |
| 가중치를 불러오면 안내 문구로 바뀌고 [Recognize]가 켜짐 | 아무것도 그리지 않고 누르면 `Please draw a digit first` |

| 숫자 3 인식 | Undo(Ctrl+Z)로 마지막 획 취소 |
|:---:|:---:|
| ![숫자 3](screenshots/desktop_03_digit3_result.png) | ![획 취소](screenshots/desktop_04_undo_stroke.png) |
| `Predicted Digit: 3` · `Confidence: 99.98%`, 28×28 모델 입력과 0~9 확률 막대 | 아래 획을 지우면 남은 획으로 다시 예측(7, 60.62%) — 실시간 갱신 확인 |

| 숫자 7 인식 | 왼쪽 위 구석의 작은 4 |
|:---:|:---:|
| ![숫자 7](screenshots/desktop_05_digit7_result.png) | ![작은 4](screenshots/desktop_06_small_digit4.png) |
| 한 번에 그린 7 → 99.99% | 작고 치우친 글씨도 크롭·무게중심 정렬 후 4로 인식(98.46%) |

**확인 포인트** 획을 그을 때마다 결과 갱신 · `Model input`이 흰 글씨/검은 배경 28×28로 가운데 정렬 · `Enter` 인식, `Esc` 지우기, `Ctrl+Z` 획 취소

## 웹 버전 (Canvas + JavaScript)

### 1. 첫 화면

`model.js`를 불러오면 하단에 `MNIST test accuracy: 98.14%`가 표시됩니다.

![웹 첫 화면](screenshots/web_01_initial.png)

### 2. 빈 캔버스에서 Recognize

![웹 빈 캔버스 경고](screenshots/web_02_empty_warning.png)

### 3. 숫자 3 실시간 예측

`Live prediction`이 켜져 있어 획을 그을 때마다 예측합니다. 가장 높은 확률 행이 강조됩니다.

![웹 숫자 3](screenshots/web_03_digit3_live.png)

### 4. 숫자 1

![웹 숫자 1](screenshots/web_04_digit1.png)

### 5. 모바일 (390px)에서 숫자 7

두 패널이 세로로 쌓이고, 손가락·펜 입력(Pointer Events)으로 그릴 수 있습니다.

<img src="screenshots/web_05_mobile_digit7.png" alt="모바일 숫자 7" width="300">

## 두 버전 비교

같은 획 모양(3, 7)을 두 버전에 넣으면 같은 숫자로 인식합니다. 두 전처리가 같은 28×28 입력을 만드는지는 [`tests/test_parity.py`](tests/test_parity.py)가 자동으로 확인합니다(무게중심 차이 최대 0.11px, 평균 픽셀 차이 최대 0.016).
