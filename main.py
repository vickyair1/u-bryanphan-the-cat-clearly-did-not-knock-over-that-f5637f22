#!/usr/bin/env python3
"""The cat was never anywhere near that mug. The paw prints disagree."""

import shutil
import sys
from pathlib import Path

CAP = 1024 * 1024
MAGICS = (b"\x89PNG\r\n\x1a\n", b"\xff\xd8\xff")


def check(path: Path) -> int:
    size = path.stat().st_size
    if not 0 < size <= CAP:
        raise SystemExit(f"entry.png is {size} bytes, gate cap is {CAP}")
    with path.open("rb") as fh:
        head = fh.read(8)
    if not head.startswith(MAGICS):
        raise SystemExit("entry.png is neither PNG nor JPEG")
    return size


def main(argv: list[str]) -> int:
    source = Path(__file__).resolve().parent / "entry.png"
    target = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.png")
    expected = check(source)
    target.resolve().parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target)
    if check(target) != expected:
        raise SystemExit("delivered image differs from the shipped one")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
