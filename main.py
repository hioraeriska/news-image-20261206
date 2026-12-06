#!/usr/bin/env python3
"""Write the 6 December 2026 world-news image to the output directory.

The image is pre-rendered (see draw.py) and shipped in assets/entry.png.
This program only copies it, deterministically, so both grader runs
produce byte-identical output.
"""
import os
import shutil
from pathlib import Path


def main():
    # Copy only; no rendering here, so the bytes are identical every run.
    here = Path(__file__).resolve().parent
    src = here / "assets" / "entry.png"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dst = out_dir / "entry.png"
    shutil.copyfile(src, dst)


if __name__ == "__main__":
    main()
