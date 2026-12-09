# File    : tools/check_videos.py
# Created : 2026-12-08 (KST, UTC+09:00)
# Purpose : Check that the demo videos V1~V9 are described the same way
#           everywhere they appear, so a video marked done in one place is
#           not still "촬영 예정" (planned) in another.
#             1. Root README 3장 table       (scene, status, link)
#             2. Root README 2장 step tables (status, save path)
#             3. Weekly README top table     (status, save path)
#             4. Weekly README 「시연 영상」 table (scene, status, file path)
#             5. Weekly SCREENSHOTS.md        (status)
#             6. Root SCREENSHOTS.md          (status)
#             7. Root README 「주차별 연결 지도」 (status)
#           It also reports which media files exist under WeekNN-*/media/
#           and warns when a file exists but the video is still planned,
#           or when a file is larger than 10 MB (GitHub warns at 50 MB and
#           refuses files over 100 MB).
# Usage   : python tools/check_videos.py   (exit code 1 when inconsistent)

from __future__ import annotations

import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

# ID -> (week folder, file name under media/, scene text)
VIDEOS = {
    "V1": ("Week01-StartPage", "demo.mp4"),
    "V2": ("Week02-Portfolio", "demo.mp4"),
    "V3": ("Week03-DigitRecognition", "demo-web.mp4"),
    "V4": ("Week03-DigitRecognition", "demo-desktop.mp4"),
    "V5": ("Week04-TodoApp", "demo.mp4"),
    "V6": ("Week05-06-SmartTodo", "demo-week05.mp4"),
    "V7": ("Week05-06-SmartTodo", "demo-week06.mp4"),
    "V8": ("Week07-08-QuizGame", "demo-quiz.mp4"),
    "V9": ("Week07-08-QuizGame", "demo-commands.mp4"),
}
STATUS = re.compile(r"`(촬영 예정|완료)`")
MB = 1024 * 1024


def statuses_in(path: pathlib.Path, vid: str) -> list[tuple[str, str]]:
    """(place label, status) for every line of `path` that describes `vid`."""
    found = []
    text = path.read_text(encoding="utf-8").splitlines()
    for no, line in enumerate(text, 1):
        # Skip range mentions such as "V1~V9" (instructions, not a status).
        clean = re.sub(r"V\d~V\d", "", line)
        if not re.search(rf"(^\|\s*{vid}\s*\||\*\*{vid} ·|\b{vid}\b[^|]*`)", clean):
            continue
        line = clean
        # A line may mention several IDs (e.g. "V3 · V4 `촬영 예정`"):
        # take the status that follows this ID.
        seg = line[line.find(vid):]
        m = STATUS.search(seg)
        if m:
            found.append((f"{path.relative_to(ROOT)}:{no}", m.group(1)))
    return found


def scene_of(path: pathlib.Path, vid: str, col: int) -> str | None:
    for line in path.read_text(encoding="utf-8").splitlines():
        if re.match(rf"^\|\s*{vid}\s*\|", line):
            return [c.strip() for c in line.strip("|").split("|")][col]
    return None


def main() -> int:
    problems: list[str] = []
    readme = ROOT / "README.md"
    rows = []
    for vid, (week, name) in VIDEOS.items():
        places: list[tuple[str, str]] = []
        files = [readme, ROOT / "SCREENSHOTS.md",
                 ROOT / week / "README.md", ROOT / week / "SCREENSHOTS.md"]
        for f in files:
            places += statuses_in(f, vid)
        kinds = sorted({s for _, s in places})
        media = ROOT / week / "media" / name
        size = media.stat().st_size / MB if media.exists() else None

        # Expect: root 3장 + root 2장 + root map + root SCREENSHOTS
        #         + weekly top + weekly table + weekly SCREENSHOTS = 7 places
        if len(places) != 7:
            problems.append(f"{vid}: found in {len(places)} places (expected 7)")
        if len(kinds) > 1:
            problems.append(f"{vid}: mixed status {kinds} -> "
                            + ", ".join(f"{p}={s}" for p, s in places))
        if media.exists() and kinds == ["촬영 예정"]:
            problems.append(f"{vid}: {media.relative_to(ROOT)} exists "
                            "but status is still 촬영 예정")
        if size is not None and size > 10:
            problems.append(f"{vid}: {name} is {size:.1f} MB (10 MB or less recommended)")

        root_scene = scene_of(readme, vid, 3)
        week_scene = scene_of(ROOT / week / "README.md", vid, 2)
        if root_scene and week_scene and root_scene != week_scene:
            problems.append(f"{vid}: scene differs (root 3장 vs {week}/README.md)")

        rows.append((vid, kinds[0] if len(kinds) == 1 else "/".join(kinds),
                     len(places),
                     f"{size:.1f} MB" if size is not None else "-"))

    print("ID  status      places  media file")
    for vid, st, n, sz in rows:
        print(f"{vid}  {st:<10}  {n:>6}  {sz}")
    done = sum(1 for _, st, _, _ in rows if st == "완료")
    print(f"done {done}/9")
    for p in problems:
        print("PROBLEM", p)
    print(f"{len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
