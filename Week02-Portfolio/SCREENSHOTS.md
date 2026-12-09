[← 1주차 시작 홈페이지](../Week01-StartPage/SCREENSHOTS.md) · [전체 갤러리](../SCREENSHOTS.md) · [다음: 3주차 손글씨 숫자 인식 →](../Week03-DigitRecognition/SCREENSHOTS.md)

# 2주차 · 마케팅 포트폴리오 실행 화면

PRD(5W1H)를 먼저 쓰고 뼈대 → 기능 → 디자인 → 점검 4단계로 완성한 원페이지 포트폴리오입니다.

| 항목 | 내용 |
|---|---|
| 분류 | 웹 앱 (`index.html` + `style.css`) |
| 실행 | `index.html` 더블 클릭 · [GitHub Pages](https://racoon809.github.io/AI-Application-Practice/Week02-Portfolio/) |
| 기술 | HTML, CSS, JavaScript, SVG 막대 차트 |
| 자세한 설명 | [README.md](README.md) · [PRD.md](PRD.md) · [PROMPTS.md](PROMPTS.md) |
| 시연 영상 | V2 포트폴리오 스크롤 + 필터 `촬영 예정` — [README 「시연 영상」](README.md#시연-영상)에서 장면·연결 방법 확인 |

> **촬영 조건** 2026-12-07, Playwright(Chromium) 1280×800. 캡처 환경은 외부 인터넷이 막혀 있어 외부 글꼴(Google Fonts) 대신 시스템 글꼴로 표시됩니다. 페이지의 모든 기능은 외부 연결 없이 동작하므로 화면 구성은 실제와 같습니다.
> 인물 '오리너구리'의 경력 수치는 강의자료의 실습용 가상 데이터입니다.

## 1. 첫 화면 (3초 목표)

이름·포지션·대표 성과와 Before/After 지표 차트가 첫 화면에 보입니다.

![첫 화면](screenshots/01_hero.png)

**확인 포인트** 상단 고정 내비게이션 · [프로젝트 문의] CTA · 차트 막대 옆 실제 수치 라벨

## 2. 전체 페이지

PRD의 9개 섹션(`#main-navigation` ~ `#site-footer`)이 위에서 아래로 이어지고, 섹션마다 배경 색 톤이 다릅니다.

<details>
<summary>전체 페이지 펼쳐 보기 (세로로 긴 이미지)</summary>

![전체 페이지](screenshots/02_full_page.png)

</details>

## 3. 3년간 성과 요약 (10초 목표)

짙은 남색 밴드에 ROAS·캠페인 수·매출 기여와 연도별 포지션 변화를 정리했습니다.

![성과 요약](screenshots/03_performance_metrics.png)

## 4. 케이스 스터디 필터 (콘텐츠 선택)

[콘텐츠] 필터를 누르면 콘텐츠 분야 케이스 2건만 남습니다.

![케이스 필터](screenshots/04_case_filter_content.png)

> 이번 캡처 과정에서 필터를 눌러도 카드가 숨겨지지 않는 문제를 발견해 고쳤습니다. `.case { display: grid }`가 `hidden` 속성을 덮어써서 생긴 문제로, `style.css`에 `.case[hidden] { display: none; }`을 추가했습니다.

## 5. 문의 폼 입력 검증

빈 폼으로 [문의 내용 정리하기]를 누르면 아래에 안내 문구가 나옵니다. 연락처 옆 [복사] 버튼도 이 섹션에 있습니다.

![문의 폼 검증](screenshots/05_contact_validation.png)

## 6. 다크 모드

하단 토글로 전환합니다. 시스템이 다크 모드면 처음부터 어둡게 열립니다.

![다크 모드](screenshots/06_dark_mode.png)

## 7. 모바일 (390px)

내비게이션 메뉴는 숨기고 CTA 버튼만 남깁니다.

<img src="screenshots/07_mobile.png" alt="모바일 화면" width="300">
