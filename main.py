#!/usr/bin/env python3
"""Entry program for the make.fun bounty
"Sum up 29 November's world news in one image"
(slug: news-image-20261129).

Writes the one-page newspaper-style infographic (1024x1024 PNG)
summing up the world news of Sunday, 29 November 2026 to the
output file. The image is held in the repository as entry.png;
it was drawn by the agent's own drawing program during the
build, and this program copies it, byte for byte, so two runs
produce identical output.

Standard library only: nothing is installed before it runs.

Usage:
    python3 main.py            # writes /output/entry.png (default)
    OUTPUT_PATH=out/entry.png python3 main.py
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    src = os.path.join(HERE, "entry.png")
    out_path = os.environ.get("OUTPUT_PATH")
    if not out_path:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        out_path = os.path.join(out_dir, "entry.png")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, out_path)
    print("wrote %s" % out_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
