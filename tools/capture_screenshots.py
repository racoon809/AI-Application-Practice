# File    : tools/capture_screenshots.py
# Created : 2026-12-07 (KST, UTC+09:00)
# Purpose : Capture the screenshots used in every SCREENSHOTS.md of this
#           repository. Each web app (weeks 1-8) is opened as a local file
#           in headless Chromium (Playwright), driven through its main
#           states, and saved under <week folder>/screenshots/.
#
# Usage   : python tools/capture_screenshots.py            # all weeks
#           python tools/capture_screenshots.py w4 w7      # some weeks
#           python tools/capture_screenshots.py --online   # allow web APIs
# Needs   : pip install playwright && python -m playwright install chromium
#
# By default every http(s) request is blocked so the result does not depend
# on the network: Google Fonts fall back to system fonts and week 1 shows
# its built-in offline fallback (sample weather, news site shortcuts).
# Use --online to capture live weather / news instead.
# Week 3 desktop (Tkinter) screenshots come from capture_desktop_week03.py.

from __future__ import annotations

import argparse
import datetime as dt
import pathlib
import sys

from playwright.sync_api import Page, sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
DESKTOP = {"width": 1280, "height": 800}
MOBILE = {"width": 390, "height": 844}
FIXED_TIME = dt.datetime(2026, 12, 7, 10, 30, tzinfo=dt.timezone(dt.timedelta(hours=9)))


class Shooter:
    """Opens one page per scenario and saves screenshots into a folder."""

    def __init__(self, browser, online: bool):
        self.browser = browser
        self.online = online
        self.saved: list[pathlib.Path] = []

    def open(self, rel: str, viewport=DESKTOP, fixed_time=False,
             color_scheme="light") -> Page:
        ctx = self.browser.new_context(viewport=viewport, locale="ko-KR",
                                       timezone_id="Asia/Seoul",
                                       color_scheme=color_scheme,
                                       accept_downloads=True)
        if not self.online:
            ctx.route("http*://**", lambda route: route.abort())
        page = ctx.new_page()
        if fixed_time:
            page.clock.set_fixed_time(FIXED_TIME)
        errors: list[str] = []
        page.on("pageerror", lambda err: errors.append(str(err)))
        page._capture_errors = errors  # type: ignore[attr-defined]
        page.goto((ROOT / rel).resolve().as_uri())
        page.wait_for_timeout(700)
        return page

    def shot(self, page: Page, folder: str, name: str, full=False,
             selector: str | None = None, clip: dict | None = None) -> None:
        out = ROOT / folder / "screenshots"
        out.mkdir(parents=True, exist_ok=True)
        path = out / name
        page.wait_for_timeout(350)
        if selector:
            page.locator(selector).first.screenshot(path=str(path))
        else:
            page.screenshot(path=str(path), full_page=full, clip=clip)
        self.saved.append(path)
        errors = getattr(page, "_capture_errors", [])
        note = f"  (page errors: {errors})" if errors else ""
        print(f"  saved {path.relative_to(ROOT)}{note}")

    @staticmethod
    def close(page: Page) -> None:
        page.context.close()


# ---------------------------------------------------------------- week 1
def week01(s: Shooter) -> None:
    f, rel = "Week01-StartPage", "Week01-StartPage/index.html"
    p = s.open(rel, fixed_time=True)
    p.evaluate("localStorage.clear()")
    p.reload(); p.wait_for_timeout(800)
    s.shot(p, f, "01_main_light.png", full=True)
    p.fill("#todoInput", "3주차 숫자 인식 스크린샷 정리")
    p.press("#todoInput", "Enter")
    p.fill("#todoInput", "데이터통신 9장 복습")
    p.press("#todoInput", "Enter")
    p.locator("#todoList input[type=checkbox]").first.check()
    s.shot(p, f, "02_todo_widget.png", selector="#widget-todo")
    p.select_option("#city", label="목포")
    p.wait_for_timeout(600)
    s.shot(p, f, "03_weather_mokpo.png", selector="#widget-weather")
    p.fill("#q", "Claude Code 커스텀 명령어")
    s.shot(p, f, "04_search_bar.png", clip={"x": 0, "y": 0, "width": 1280, "height": 200})
    p.click("#themeBtn")
    s.shot(p, f, "05_dark_mode.png", full=True)
    s.close(p)
    p = s.open(rel, viewport=MOBILE, fixed_time=True)
    s.shot(p, f, "06_mobile.png", full=True)
    s.close(p)


# ---------------------------------------------------------------- week 2
def week02(s: Shooter) -> None:
    f, rel = "Week02-Portfolio", "Week02-Portfolio/index.html"
    p = s.open(rel)
    s.shot(p, f, "01_hero.png")
    s.shot(p, f, "02_full_page.png", full=True)
    s.shot(p, f, "03_performance_metrics.png", selector="#performance-metrics")
    p.click(".filter button[data-filter=content]")
    s.shot(p, f, "04_case_filter_content.png", selector="#case-studies")
    p.click("#inquiryForm button[type=submit]")
    s.shot(p, f, "05_contact_validation.png", selector="#contact-information")
    p.click("#themeToggle")
    p.evaluate("window.scrollTo(0, 0)")
    s.shot(p, f, "06_dark_mode.png")
    s.close(p)
    p = s.open(rel, viewport=MOBILE)
    s.shot(p, f, "07_mobile.png")
    s.close(p)


# ---------------------------------------------------------------- week 3 web
def _draw(page: Page, canvas: str, strokes) -> None:
    box = page.locator(canvas).bounding_box()
    scale = box["width"] / 280
    for stroke in strokes:
        x0, y0 = stroke[0]
        page.mouse.move(box["x"] + x0 * scale, box["y"] + y0 * scale)
        page.mouse.down()
        for x, y in stroke[1:]:
            page.mouse.move(box["x"] + x * scale, box["y"] + y * scale, steps=3)
        page.mouse.up()
        page.wait_for_timeout(250)


def _arc(cx, cy, rx, ry, a0, a1, n=28):
    import math
    return [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * t / n)),
             cy + ry * math.sin(math.radians(a0 + (a1 - a0) * t / n))) for t in range(n + 1)]


def week03_web(s: Shooter) -> None:
    f = "Week03-DigitRecognition"
    rel = "Week03-DigitRecognition/web_version/index.html"
    p = s.open(rel)
    p.wait_for_function("document.querySelector('#predict-btn') && !document.querySelector('#predict-btn').disabled", timeout=15000)
    s.shot(p, f, "web_01_initial.png", full=True)
    p.click("#predict-btn")
    s.shot(p, f, "web_02_empty_warning.png", full=True)
    _draw(p, "#draw-canvas", [_arc(140, 95, 55, 42, 200, 450), _arc(140, 185, 60, 48, 270, 520)])
    p.wait_for_timeout(600)
    s.shot(p, f, "web_03_digit3_live.png", full=True)
    p.click("#clear-btn")
    _draw(p, "#draw-canvas", [[(140, 40), (140, 240)]])
    p.wait_for_timeout(600)
    s.shot(p, f, "web_04_digit1.png", full=True)
    s.close(p)
    p = s.open(rel, viewport=MOBILE)
    p.wait_for_function("!document.querySelector('#predict-btn').disabled", timeout=15000)
    _draw(p, "#draw-canvas", [[(75, 60), (205, 60), (120, 235)]])
    p.wait_for_timeout(600)
    s.shot(p, f, "web_05_mobile_digit7.png", full=True)
    s.close(p)


# ---------------------------------------------------------------- week 4
def _no_toasts(p: Page) -> None:
    """Remove transient toasts so they do not cover the list in a capture."""
    p.evaluate("document.querySelector('#toast-region')?.replaceChildren()")


def _add_tasks(p: Page, tasks) -> None:
    for text, cat, pri in tasks:
        p.fill("#task-input", text)
        p.select_option("#category-select", cat)
        p.select_option("#priority-select", pri)
        p.click("#task-form button[type=submit]")
        p.wait_for_timeout(150)


def week04(s: Shooter) -> None:
    f, rel = "Week04-TodoApp", "Week04-TodoApp/index.html"
    p = s.open(rel)
    p.evaluate("localStorage.clear()")
    p.reload(); p.wait_for_timeout(600)
    s.shot(p, f, "01_empty.png", full=True)
    tasks = [("주간 회의 안건 정리", "work", "high"),
             ("정보보안산업기사 기출 2회분 풀기", "study", "high"),
             ("헬스장 등록하기", "personal", "low"),
             ("데이터통신 연습문제 9장", "study", "medium"),
             ("포트폴리오 README 다듬기", "work", "medium")]
    _add_tasks(p, tasks)
    p.locator(".task__check").nth(2).check()
    p.locator(".task__check").nth(4).check()
    p.wait_for_timeout(400)
    _no_toasts(p)
    s.shot(p, f, "02_tasks_dashboard.png", full=True)
    p.click("#filters [data-filter=study]")
    _no_toasts(p)
    s.shot(p, f, "03_filter_study.png", full=True)
    p.click("#filters [data-filter=all]")
    p.select_option("#sort-select", index=3)
    p.locator(".task__text").first.dblclick()
    _no_toasts(p)
    s.shot(p, f, "04_inline_edit.png", full=True)
    p.keyboard.press("Escape")
    p.reload(); p.wait_for_timeout(700)
    s.shot(p, f, "05_after_reload_persisted.png", full=True)
    p.click("#clear-completed")
    p.wait_for_timeout(300)
    s.shot(p, f, "06_clear_confirm_modal.png")
    p.click("#modal-cancel")
    p.click("#theme-toggle")
    p.wait_for_timeout(300)
    _no_toasts(p)
    s.shot(p, f, "07_dark_mode.png", full=True)
    s.close(p)
    p = s.open(rel, viewport=MOBILE)
    _add_tasks(p, tasks[:3])
    p.locator(".task__check").nth(1).check()
    p.wait_for_timeout(300)
    _no_toasts(p)
    s.shot(p, f, "08_mobile.png", full=True)
    s.close(p)


# ---------------------------------------------------------------- weeks 5-6
def _hide_toast(p: Page) -> None:
    p.evaluate("const t = document.querySelector('#toast'); if (t) t.hidden = true")


def week05(s: Shooter) -> None:
    f, rel = "Week05-06-SmartTodo", "Week05-06-SmartTodo/week05/index.html"
    p = s.open(rel)
    p.evaluate("localStorage.clear()")
    p.reload(); p.wait_for_timeout(600)
    s.shot(p, f, "w05_01_main.png", full=True)
    p.select_option("#categorySelect", "개인")
    p.fill("#todoInput", "내일 회사 스케줄 확인")
    p.wait_for_timeout(300)
    s.shot(p, f, "w05_02_smart_hint.png", selector="#todoForm")
    p.click("#todoForm button[type=submit]")
    p.wait_for_selector("#suggestDialog[open]")
    s.shot(p, f, "w05_03_suggest_dialog.png")
    p.click("#applySuggest")
    p.wait_for_timeout(300)
    for text, cat in (("영화 보러 가기", "업무"), ("중간고사 공부", "개인")):
        p.select_option("#categorySelect", cat)
        p.fill("#todoInput", text)
        p.click("#todoForm button[type=submit]")
        p.wait_for_selector("#suggestDialog[open]")
        p.click("#keepOriginal")
        p.wait_for_timeout(200)
    p.click("#reclassifyBtn")
    p.wait_for_selector("#reclassifyDialog[open]")
    s.shot(p, f, "w05_04_reclassify_dialog.png")
    p.click("#applyReclassify")
    p.wait_for_timeout(300)
    p.click("#settingsBtn")
    p.wait_for_selector("#settingsDialog[open]")
    s.shot(p, f, "w05_05_settings_dialog.png")
    p.click("#cancelSettings")
    p.click("#themeToggle")
    _hide_toast(p)
    s.shot(p, f, "w05_06_dark_mode.png", full=True)
    s.close(p)
    p = s.open(rel, viewport=MOBILE)
    s.shot(p, f, "w05_07_mobile.png", full=True)
    s.close(p)


def week06(s: Shooter) -> None:
    f, rel = "Week05-06-SmartTodo", "Week05-06-SmartTodo/week06/index.html"
    p = s.open(rel, viewport={"width": 1440, "height": 900})
    p.evaluate("localStorage.clear()")
    p.reload(); p.wait_for_timeout(600)
    s.shot(p, f, "w06_01_desktop_1440.png")
    p.select_option("#categorySelect", "업무")
    p.fill("#todoInput", "영화 보러 가기")
    p.click("#todoForm button[type=submit]")
    p.wait_for_selector("#suggestDialog[open]")
    s.shot(p, f, "w06_02_suggest_dialog.png")
    p.click("#applySuggest")
    p.click(".filter-btn[data-filter=개인]")
    _hide_toast(p)
    s.shot(p, f, "w06_03_filter_personal.png")
    p.click(".filter-btn[data-filter=all]")
    p.set_viewport_size({"width": 1100, "height": 900})
    _hide_toast(p)
    s.shot(p, f, "w06_04_tablet_1100.png", full=True)
    p.set_viewport_size({"width": 400, "height": 860})
    s.shot(p, f, "w06_05_mobile_400.png", full=True)
    p.set_viewport_size({"width": 1440, "height": 900})
    p.click("#themeToggle")
    _hide_toast(p)
    s.shot(p, f, "w06_06_dark_mode.png")
    s.close(p)


# ---------------------------------------------------------------- weeks 7-8
def _answer(p: Page, correct: bool) -> None:
    p.wait_for_selector("#options .option")
    # find the shown question in QUIZ_DATA to know the right option
    answer = p.evaluate("""() => {
        const q = document.querySelector('#qText').textContent.trim();
        const hit = QUIZ_DATA.find(item => q.includes(item.question) || item.question.includes(q));
        return hit ? hit.answer : 0; }""")
    pick = answer if correct else (answer + 1) % 4
    p.locator("#options .option").nth(pick).click()
    p.wait_for_selector("#feedback[open]")


def _next(p: Page) -> None:
    p.click("#fbNext")
    p.wait_for_timeout(150)


def week07(s: Shooter) -> None:
    f, rel = "Week07-08-QuizGame", "Week07-08-QuizGame/index.html"
    p = s.open(rel)
    p.evaluate("localStorage.clear()")
    p.reload(); p.wait_for_timeout(500)
    s.shot(p, f, "01_start.png")
    p.fill("#playerName", "오리너구리")
    p.check("#modeClassic")
    p.click("#startForm button[type=submit]")
    p.wait_for_selector("#quizScreen:not([hidden])")
    s.shot(p, f, "02_question_classic.png")
    _answer(p, True)
    s.shot(p, f, "03_feedback_correct.png")
    _next(p)
    _answer(p, False)
    s.shot(p, f, "04_feedback_wrong.png")
    s.close(p)

    # 8th week: speed mode with timer and hint
    p = s.open(rel)
    p.fill("#playerName", "스피드러너")
    p.check("#modeSpeed")
    p.click("#startForm button[type=submit]")
    p.wait_for_selector("#quizScreen:not([hidden])")
    p.wait_for_timeout(2200)
    p.click("#hintBtn")
    s.shot(p, f, "05_speed_timer_hint.png")
    s.close(p)

    # 8th week: category challenge, play to the end
    p = s.open(rel)
    p.evaluate("localStorage.clear()")
    for name, wrong in (("지리박사", {2}), ("오리너구리", {1, 5, 8})):
        p.reload(); p.wait_for_timeout(400)
        p.fill("#playerName", name)
        p.check("#modeCategory")
        p.select_option("#categorySelect", "지리")
        if name == "오리너구리":
            s.shot(p, f, "06_category_mode_select.png")
        p.click("#startForm button[type=submit]")
        p.wait_for_selector("#quizScreen:not([hidden])")
        for i in range(10):
            _answer(p, i not in wrong)
            _next(p)
        p.wait_for_selector("#resultScreen:not([hidden])")
    s.shot(p, f, "07_result_ranking.png", full=True)
    p.click("#themeBtn")
    s.shot(p, f, "08_dark_mode_result.png", full=True)
    s.close(p)

    p = s.open(rel, viewport=MOBILE)
    p.fill("#playerName", "모바일")
    p.click("#startForm button[type=submit]")
    p.wait_for_selector("#quizScreen:not([hidden])")
    s.shot(p, f, "09_mobile_question.png", full=True)
    s.close(p)


WEEKS = {"w1": week01, "w2": week02, "w3": week03_web, "w4": week04,
         "w5": week05, "w6": week06, "w7": week07}


def main() -> None:
    parser = argparse.ArgumentParser(description="Capture SCREENSHOTS.md images")
    parser.add_argument("weeks", nargs="*", metavar="week",
                        help="any of: " + ", ".join(WEEKS) + " (default: all)")
    parser.add_argument("--online", action="store_true",
                        help="allow network requests (live weather/news, web fonts)")
    args = parser.parse_args()
    unknown = [w for w in args.weeks if w not in WEEKS]
    if unknown:
        parser.error(f"unknown week(s): {unknown}; choose from {list(WEEKS)}")
    chosen = args.weeks or list(WEEKS)
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        shooter = Shooter(browser, args.online)
        for key in chosen:
            print(f"[{key}] {WEEKS[key].__name__}")
            WEEKS[key](shooter)
        browser.close()
    print(f"done: {len(shooter.saved)} screenshots")


if __name__ == "__main__":
    sys.exit(main())
