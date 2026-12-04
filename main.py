#!/usr/bin/env python3
"""THE THURSDAY GLOBE — entry point for news-image-20261203.

Copies the pre-rendered front page (entry.png, drawn locally with PIL in
render_globe.py) into the grader's output directory.

Standard library only. No network. Writes one file and nothing else.
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get(
        "MAKEFUN_BOT_DIR", "/output"
    )
    target = os.path.join(out_dir, "entry.png")

    shutil.copyfile(source, target)
    return 0


if __name__ == "__main__":
    sys.exit(main())
