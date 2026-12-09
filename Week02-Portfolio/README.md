# 2주차 · 마케팅 포트폴리오 (`Week02-Portfolio`)

> 제출자 서승하 (243441) · 컴퓨터공학과 3학년 · GitHub [racoon809](https://github.com/racoon809) · 제출일 2026-10-28 · [전체 목차](../README.md)

**실행:** [`index.html`](index.html) 더블 클릭 (설치 불필요) · 기획서: [`PRD.md`](PRD.md) · 프롬프트: [`PROMPTS.md`](PROMPTS.md) · 실행 화면: [`SCREENSHOTS.md`](SCREENSHOTS.md) · 작업 규칙: [`CLAUDE.md`](CLAUDE.md)

**실습 화면과 시연 영상**

| 대표 실습 화면 | 시연 영상 |
|:---:|:---|
| <img src="screenshots/04_case_filter_content.png" alt="포트폴리오 스크롤 + 필터" width="280"> | **V2 · 포트폴리오 스크롤 + 필터** — `촬영 예정`<br>장면: 메뉴 이동 → 퍼포먼스(1장)·콘텐츠(2장) 필터 → 폼 검증<br>저장 경로: `Week02-Portfolio/media/demo.mp4` (15~30초, .mp4 H.264, 10MB 이하) |

PRD를 먼저 쓰고, **뼈대 → 기능 → 디자인 → 점검** 4단계로 클로드에게 요청해 완성한 포트폴리오 웹페이지입니다.
각 단계는 **요청 → 생성 → 확인 → 수정** 사이클을 반복했습니다.

| 파일 | 설명 |
|---|---|
| `PRD.md` | 5W1H 템플릿으로 작성한 제품 기획서 |
| `PROMPTS.md` | PRD·4단계 프롬프트 원문과 수정 기록 |
| `SCREENSHOTS.md`, `screenshots/` | 실행 화면 7장 |
| `CLAUDE.md` | 이 폴더 작업 규칙 |
| `index.html` | 최종 포트폴리오 구조와 동작 (HTML + JavaScript) |
| `style.css` | 디자인 (섹션별 색상 톤, 반응형, 다크 모드) |

> 페이지 속 인물 '오리너구리'의 경력 수치는 강의자료의 실습용 가상 데이터입니다. 추천사·연락처는 예시이므로 본인 정보로 바꿔 쓰세요.

## 교수님 실행 가이드 (단계별)

**사전 요구사항** 웹 브라우저만 있으면 됩니다. (글꼴만 인터넷에서 불러오며, 오프라인이면 시스템 글꼴로 표시)
**진입점** [`index.html`](index.html) · [GitHub Pages](https://racoon809.github.io/AI-Application-Practice/Week02-Portfolio/)

1. `index.html`을 더블 클릭합니다. 이름·포지션·대표 성과와 Before/After 차트가 첫 화면에 보입니다.
2. 상단 메뉴를 눌러 각 섹션으로 이동합니다.
3. 「대표 프로젝트 3선」에서 **[퍼포먼스] → [콘텐츠] → [전체]**를 차례로 누릅니다. 카드가 **1장 → 2장 → 3장**이면 정상입니다.
4. 빈 문의 폼으로 **[문의 내용 정리하기]**를 눌러 안내 문구를 확인합니다.
5. 맨 아래 토글로 다크 모드를 켜고, 창을 좁혀 모바일 화면을 봅니다.

| 1. 첫 화면 | 3. 케이스 필터 (콘텐츠) | 4. 문의 폼 검증 |
|:---:|:---:|:---:|
| ![첫 화면](screenshots/01_hero.png) | ![필터](screenshots/04_case_filter_content.png) | ![폼](screenshots/05_contact_validation.png) |
| **2. 성과 요약** | **5. 다크 모드** | **5. 모바일** |
| ![성과](screenshots/03_performance_metrics.png) | ![다크](screenshots/06_dark_mode.png) | <img src="screenshots/07_mobile.png" alt="모바일" width="150"> |

> **2026-12-07 버그 수정** — 원래 제출본은 필터를 눌러도 카드가 숨겨지지 않았습니다. `.case { display: grid }`가 `hidden` 속성을 덮어썼기 때문입니다. [`style.css`](style.css) 118행에 `.case[hidden] { display: none; }`을 추가해, 보이는 카드 수가 퍼포먼스 3 → **1**, 콘텐츠 3 → **2**, 전체 3 → 3으로 바뀌는 것을 Playwright로 확인했습니다.

## 단계별 프롬프트 기록

PRD 작성 프롬프트와 뼈대 → 기능 → 디자인 → 점검 4단계에서 입력한 프롬프트 원문, 단계마다 확인·수정한 내용은 **[PROMPTS.md](PROMPTS.md)**에 정리했습니다.

| 단계 | 요약 |
|---|---|
| 1. 뼈대 | PRD 기반 HTML 구조, 9개 섹션 고유 ID → 성과 리스트·차트 위치 수정 |
| 2. 기능 | 3년 차 경력·성과·스킬·케이스 데이터 반영 |
| 3. 디자인 | 워드프레스 포트폴리오 테마 참고, 섹션별 색상 밴드 |
| 4. 점검 | 모바일 메뉴, 차트 스케일·라벨, 폼 검증·연락처 복사 개선 |

## 실행·게시
- 로컬: `index.html` 더블 클릭 (설치 불필요)
- 클로드 아티팩트: 아티팩트 상단 **[게시] → [게시 및 링크 복사]** → 로그아웃한 창(시크릿 창)에서 열리는지 확인

| 구분 | 링크 |
|---|---|
| Claude 아티팩트 | https://claude.ai/artifact/Lkdq7n5qtsNyY6HBGiTiC1 |
| GitHub Pages | https://racoon809.github.io/AI-Application-Practice/Week02-Portfolio/ |

## 주요 기능
- 상단 고정 내비게이션 → 섹션 이동, 「프로젝트 문의」 버튼
- Before/After 지표 막대 차트 (인스타 팔로워, 블로그 방문자)
- 케이스 스터디 분야 필터 (전체 / 퍼포먼스 / 콘텐츠) — 2026-12-07 카드가 숨겨지지 않던 CSS 문제 수정
- 연락처 복사 버튼, 문의 폼 입력 검증
- 다크 모드 (시스템 설정 자동 반영 + 하단 토글)

## 시연 영상

| ID | 영상 | 보여 줄 장면 (15~30초) | 같이 볼 스크린샷 | 상태 | 연결 방식 | 영상 링크 | 파일로 넣을 때 |
|---|---|---|---|---|---|---|---|
| V2 | 포트폴리오 스크롤 + 필터 | 메뉴 이동 → 퍼포먼스(1장)·콘텐츠(2장) 필터 → 폼 검증 | [01_hero](screenshots/01_hero.png) · [04_case_filter_content](screenshots/04_case_filter_content.png) · [05_contact_validation](screenshots/05_contact_validation.png) | `촬영 예정` | (업로드 후 선택) | (업로드 후 입력) | `media/demo.mp4` |

영상 넣는 절차와 연결 방식은 루트 README [3장 시연 영상](../README.md#3-시연-영상)과 같습니다. GitHub 업로드 방식은 이 파일 편집 화면에 `.mp4`(H.264, 10MB 이하 권장)를 끌어다 놓아 생기는 `https://github.com/user-attachments/assets/...` 주소를 **이 줄 아래에 한 줄로** 두면 README 안에서 바로 재생됩니다. 그다음 위 표의 상태를 `완료`로 바꾸고, 맨 위 「실습 화면과 시연 영상」 표와 루트 README 3장도 같이 고칩니다.

## 제출·수정 이력

| 구분 | 내용 |
|---|---|
| 흐름 | [1주차](../Week01-StartPage/) → **2주차(이 폴더)** → [3주차 숫자 인식](../Week03-DigitRecognition/) |
| 최초 제출 (2026-10-28) | [PRD.md](PRD.md)(원본, 5W1H) + 포트폴리오 `index.html`·`style.css` + claude.ai 아티팩트 |
| 추가 실습 | 없음 (단독 실습) |
| 2026-12-07 수정 | **`style.css` 케이스 필터 버그 수정** (위 안내) · PRD 완료 기준 재점검 |
| 2026-12-07 추가 | [PROMPTS.md](PROMPTS.md), [CLAUDE.md](CLAUDE.md), 스크린샷 7장, 이 실행 가이드 |
