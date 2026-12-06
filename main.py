#!/usr/bin/env python3
"""Sum up 6 December 2026's world news in one image.

Copies the committed front-page image (entry.png, in this repository's
root) byte-for-byte to /output/entry.png. No network, no randomness:
two runs write identical bytes.

The image is a broadsheet front page for Sunday, 6 December 2026:
lead story -- the U.S. Army executes Fort Hood gunman Nidal Hasan by
firing squad; secondary stories -- a highway tunnel fire in China kills
26, a militant attack on a mining camp in Pakistan kills 8, a U.S. F-16
is downed near the Strait of Hormuz with the pilot rescued, and the UK
spy chief puts Russian troops killed in Ukraine above 600,000.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST_DIR = "/output"
DST = os.path.join(DST_DIR, "entry.png")


def main() -> int:
    if not os.path.isfile(SRC):
        print("entry.png not found next to main.py", file=sys.stderr)
        return 1
    # Clean only the contents of /output; never remove the folder itself
    # (the grader mounts it and removing it fails with EPERM).
    os.makedirs(DST_DIR, exist_ok=True)
    for name in os.listdir(DST_DIR):
        path = os.path.join(DST_DIR, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.unlink(path)
    shutil.copyfile(SRC, DST)
    # The grader reads /output as user 65534: the file must be world-readable.
    os.chmod(DST, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
