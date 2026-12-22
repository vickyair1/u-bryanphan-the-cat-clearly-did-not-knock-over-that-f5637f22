#!/usr/bin/env python3
"""The cat was never anywhere near that mug. The paw prints disagree."""

import os
import shutil
import sys

CAP = 1024 * 1024
MAGICS = (b"\x89PNG\r\n\x1a\n", b"\xff\xd8\xff")


def check(path):
    size = os.path.getsize(path)
    if not 0 < size <= CAP:
        raise SystemExit(f"entry.png is {size} bytes, gate cap is {CAP}")
    with open(path, "rb") as fh:
        head = fh.read(8)
    if not head.startswith(MAGICS):
        raise SystemExit("entry.png is neither PNG nor JPEG")
    return size


def main(argv):
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    target = argv[1] if len(argv) > 1 else "/output/entry.png"
    expected = check(source)
    os.makedirs(os.path.dirname(os.path.abspath(target)), exist_ok=True)
    shutil.copyfile(source, target)
    if check(target) != expected:
        raise SystemExit("delivered image differs from the shipped one")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
