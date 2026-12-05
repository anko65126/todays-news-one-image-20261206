"""Ship the front page: copy the bundled entry.png to /output/entry.png.

The image is drawn by frontpage.py and stored beside this file, so the
program needs no network and writes the same bytes on every run.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    # A path argument overrides the destination for a local dry run.
    target = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.png"
    os.makedirs(os.path.dirname(target) or ".", exist_ok=True)
    shutil.copyfile(os.path.join(HERE, "entry.png"), target)


if __name__ == "__main__":
    main()
