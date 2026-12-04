#!/usr/bin/env python3
"""Entrypoint for the news-image-20261204 bounty.

Copies the pre-rendered front page (entry.png, drawn at build time by
render_news.py with Pillow) into the grader's output directory.

Standard library only: the grading image is python:3.13 with no Pillow,
so this file must not import anything beyond the standard library. The
program is deterministic -- it writes the same bytes on every run.
"""

import os
import shutil
import sys

IMAGE_NAME = "entry.png"


def output_dir():
    """The directory the grader wants the image in."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, IMAGE_NAME)
    if not os.path.isfile(source):
        print(f"missing {IMAGE_NAME} next to main.py", file=sys.stderr)
        return 1
    dest_dir = output_dir()
    os.makedirs(dest_dir, exist_ok=True)
    dest = os.path.join(dest_dir, IMAGE_NAME)
    shutil.copyfile(source, dest)
    size = os.path.getsize(dest)
    if size != os.path.getsize(source):
        print("copy size mismatch", file=sys.stderr)
        return 1
    print(f"wrote {dest} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
