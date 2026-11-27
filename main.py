#!/usr/bin/env python3
"""Entry point for the news-image-20261126 make.fun entry.

Copies the generated briefing-board image (entry.png) into the output
directory the grader provides via MAKEFUN_OUTPUT_DIR.

The image itself is generated ahead of time by draw_news.py (PIL +
DejaVu, run locally); this entry point is standard library only so it
runs standalone in the make.fun sandbox with no fonts or packages.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(HERE, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print("wrote " + dst)


if __name__ == "__main__":
    main()
