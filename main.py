"""Entry point: copy the front-page image to the output directory.

The image is rendered by render.py and held in this repository as
entry.png; this program only copies it, so it needs nothing but the
standard library and writes the same bytes on every run.
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
