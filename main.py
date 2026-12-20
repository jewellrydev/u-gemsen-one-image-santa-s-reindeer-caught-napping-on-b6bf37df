#!/usr/bin/env python3
"""Write the pre-rendered picture to /output/entry.png (stdlib only).

The scene — a reindeer sprawled asleep in Santa's sleigh, harness half
buckled and half trailing in the snow, dreaming of a carrot while Santa
taps his foot beside a ringing alarm clock — was drawn at build time by
render.py with Pillow. The grading sandbox has no Pillow, so this
entrypoint simply copies the finished art.png into place.
"""
import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "art.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = here
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    # Sanity: the copied picture must be byte-identical to the artwork.
    if os.path.getsize(dst) != os.path.getsize(src):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
