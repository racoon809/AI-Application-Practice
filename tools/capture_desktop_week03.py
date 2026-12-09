# File    : tools/capture_desktop_week03.py
# Created : 2026-12-07 (KST, UTC+09:00)
# Purpose : Capture the Week03 desktop (Tkinter) screenshots used in
#           Week03-DigitRecognition/SCREENSHOTS.md. The real RecognizerWindow
#           is opened, strokes are sent as Tk mouse events, and each state is
#           grabbed from the X display.
#
# Usage   : xvfb-run -a python tools/capture_desktop_week03.py   (Linux, no display)
#           python tools/capture_desktop_week03.py               (Windows / desktop)
#           add --use-web-weights when MNIST cannot be downloaded: the trained
#           web weights (web_version/model.js, same 784-128-10 network) are
#           converted to the desktop .npz layout in a temporary copy, so the
#           repository folder is never modified.
# Needs   : numpy, pillow, tkinter (desktop_version/requirements.txt)

from __future__ import annotations

import argparse
import json
import math
import os
import pathlib
import shutil
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
WEEK = ROOT / "Week03-DigitRecognition"
OUT = WEEK / "screenshots"


def web_weights_to_npz(model_js: pathlib.Path, target: pathlib.Path) -> None:
    import numpy as np
    text = model_js.read_text(encoding="utf-8")
    model = json.loads(text[text.index("{"):text.rindex("}") + 1])
    arrays = []
    for layer in model["layers"]:
        weights = np.asarray(layer["weights"], dtype=np.float32)
        arrays += [weights.reshape(layer["inputs"], layer["outputs"]),
                   np.asarray(layer["bias"], dtype=np.float32)]
    np.savez_compressed(target, schema=3, w_hidden=arrays[0], b_hidden=arrays[1],
                        w_out=arrays[2], b_out=arrays[3],
                        meta_test_accuracy=model["test_accuracy"])


def capture(app_dir: pathlib.Path) -> None:
    sys.path.insert(0, str(app_dir))
    os.chdir(app_dir)
    import tkinter as tk
    from PIL import ImageGrab
    from model import TrainingPlan
    from gui import RecognizerWindow

    root = tk.Tk()
    win = RecognizerWindow(root, TrainingPlan(), retrain=False)

    def settle(ms=400):
        end = root.tk.call("clock", "milliseconds") + ms
        while root.tk.call("clock", "milliseconds") < end:
            root.update()
            root.after(20)

    def shot(name):
        settle(300)
        x, y = root.winfo_rootx(), root.winfo_rooty()
        box = (x, y, x + root.winfo_width(), y + root.winfo_height())
        ImageGrab.grab(bbox=box, xdisplay=os.environ.get("DISPLAY")).save(OUT / name)
        print(f"  saved {name}: {win.result_text.get()} {win.confidence_text.get()}")

    def stroke(points):
        pad = win.pad
        pad.event_generate("<ButtonPress-1>", x=points[0][0], y=points[0][1])
        for x, y in points[1:]:
            pad.event_generate("<B1-Motion>", x=x, y=y, state=0x100)
            root.update()
        pad.event_generate("<ButtonRelease-1>", x=points[-1][0], y=points[-1][1])
        root.update()

    def line(a, b, n=14):
        return [(round(a[0] + (b[0] - a[0]) * t / n), round(a[1] + (b[1] - a[1]) * t / n))
                for t in range(n + 1)]

    def arc(cx, cy, rx, ry, a0, a1, n=30):
        return [(round(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * t / n))),
                 round(cy + ry * math.sin(math.radians(a0 + (a1 - a0) * t / n))))
                for t in range(n + 1)]

    for _ in range(600):                      # wait for load / training
        settle(100)
        if win.network is not None:
            break
    shot("desktop_01_ready.png")
    win.recognize()
    shot("desktop_02_empty_warning.png")
    stroke(arc(140, 95, 55, 42, 200, 450))
    stroke(arc(140, 185, 60, 48, 270, 520))
    settle(500)
    shot("desktop_03_digit3_result.png")
    win.undo_stroke()
    shot("desktop_04_undo_stroke.png")
    win.clear_canvas()
    stroke(line((75, 60), (205, 60)) + line((205, 60), (120, 235))[1:])
    settle(500)
    shot("desktop_05_digit7_result.png")
    win.clear_canvas()
    stroke(line((70, 40), (45, 110)) + line((45, 110), (110, 110))[1:])
    stroke(line((95, 45), (95, 150)))
    settle(500)
    shot("desktop_06_small_digit4.png")
    root.destroy()


def main() -> None:
    parser = argparse.ArgumentParser(description="Capture Week03 desktop screenshots")
    parser.add_argument("--use-web-weights", action="store_true",
                        help="use web_version/model.js instead of downloading MNIST")
    args = parser.parse_args()
    OUT.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        app_dir = pathlib.Path(tmp) / "desktop_version"
        shutil.copytree(WEEK / "desktop_version", app_dir,
                        ignore=shutil.ignore_patterns("__pycache__", "tests"))
        if args.use_web_weights:
            web_weights_to_npz(WEEK / "web_version" / "model.js",
                               app_dir / "mnist_mlp_weights.npz")
        capture(app_dir)


if __name__ == "__main__":
    main()
