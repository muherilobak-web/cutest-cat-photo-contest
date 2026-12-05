#!/usr/bin/env python3
"""Cutest Cat Photo Contest -- entrypoint (v2).

Copies the pre-rendered ``entry.png`` sitting next to this file into the
output directory. That is all it does, on purpose: the sandbox that grades
this entry is not guaranteed to have Pillow, so the entrypoint uses only
the Python standard library. The illustration itself is drawn by
``draw.py`` (which needs Pillow) and committed alongside this file.

Output: ``<MAKEFUN_OUTPUT_DIR or /output>/entry.png`` (1024x1024 PNG),
file mode 0644. No network, no randomness, no dependencies.

Usage:
    python3 main.py
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)
    os.chmod(dst, 0o644)
    print(f"Wrote {dst} (1024x1024)")


if __name__ == "__main__":
    main()
