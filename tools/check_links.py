# File    : tools/check_links.py
# Created : 2026-12-07 (KST, UTC+09:00)
# Purpose : Check every relative link and image path in the repository's
#           Markdown files: the target file or folder must exist, and a
#           "#anchor" pointing into a Markdown file must match one of its
#           headings (GitHub anchor rules). External http(s) links are
#           listed but not fetched.
#           Links written inside `inline code` are examples and are skipped.
# Usage   : python tools/check_links.py        (exit code 1 when broken)

from __future__ import annotations

import pathlib
import re
import sys
import urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKIP_DIRS = {".git", "node_modules", "__pycache__", ".pytest_cache", "venv", ".venv"}
LINK = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
HTML_SRC = re.compile(r"<(?:img|a)\s[^>]*(?:src|href)=\"([^\"]+)\"")
FENCE = re.compile(r"^(```|~~~)")
INLINE_CODE = re.compile(r"`[^`]*`")


def anchors(md: pathlib.Path) -> set[str]:
    """GitHub-style anchors of all headings in a Markdown file."""
    found: set[str] = set()
    seen: dict[str, int] = {}
    in_code = False
    for line in md.read_text(encoding="utf-8").splitlines():
        if FENCE.match(line):
            in_code = not in_code
            continue
        if in_code or not line.startswith("#"):
            continue
        title = line.lstrip("#").strip()
        title = re.sub(r"`([^`]*)`", r"\1", title)
        title = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", title)
        slug = re.sub(r"[^\w\- ]", "", title.lower()).replace(" ", "-")
        count = seen.get(slug, 0)
        seen[slug] = count + 1
        found.add(slug if count == 0 else f"{slug}-{count}")
    return found


def markdown_files() -> list[pathlib.Path]:
    return sorted(p for p in ROOT.rglob("*.md")
                  if not SKIP_DIRS.intersection(p.relative_to(ROOT).parts))


def main() -> int:
    broken: list[str] = []
    checked = external = 0
    for md in markdown_files():
        in_code = False
        for number, line in enumerate(md.read_text(encoding="utf-8").splitlines(), 1):
            if FENCE.match(line.strip()):
                in_code = not in_code
                continue
            if in_code:
                continue
            line = INLINE_CODE.sub("", line)   # `code` is never rendered as a link
            for target in LINK.findall(line) + HTML_SRC.findall(line):
                if target.startswith(("http://", "https://", "mailto:")):
                    external += 1
                    continue
                checked += 1
                path_part, _, anchor = target.partition("#")
                path_part = urllib.parse.unquote(path_part)
                dest = (md.parent / path_part).resolve() if path_part else md
                where = f"{md.relative_to(ROOT)}:{number}"
                if not dest.exists():
                    broken.append(f"{where}  missing  {target}")
                elif anchor and dest.suffix == ".md" and anchor not in anchors(dest):
                    broken.append(f"{where}  anchor   {target}")
    for item in broken:
        print(item)
    print(f"checked {checked} relative links ({external} external skipped) "
          f"in {len(markdown_files())} Markdown files: {len(broken)} broken")
    return 1 if broken else 0


if __name__ == "__main__":
    sys.exit(main())
