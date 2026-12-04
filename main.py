#!/usr/bin/env python3
"""Entry program for make.fun's news-image-20261203 contest.

The repository ships the entry image as entry.png (composed by
draw2.py; draw.py is the superseded v1 page, kept for provenance);
this program copies it to the grader's output path. Standard library
only, no network. A plain byte copy, so the two grading runs write
identical bytes.
"""

import os
import shutil
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))

# The gate's caps for this competition, from the kit's RULES.txt.
BYTE_CAP = 1_048_576
SIDE_CAP = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
JPEG_MAGIC = b"\xff\xd8\xff"


def cap_warnings(path):
    """One warning string per gate cap the picture at `path` breaks.

    The sealed gate checks the whole file besides; this only keeps a
    local run honest about the two headline caps and the file type.
    """
    data = path.read_bytes()
    warnings = []
    if len(data) > BYTE_CAP:
        warnings.append(
            f"entry.png is {len(data):,} bytes, over the {BYTE_CAP:,} cap")
    if data[:8] == PNG_MAGIC and len(data) >= 24:
        width, height = struct.unpack(">II", data[16:24])
        if width > SIDE_CAP or height > SIDE_CAP:
            warnings.append(
                f"entry.png is {width}x{height}, over the "
                f"{SIDE_CAP}x{SIDE_CAP} cap")
    elif data[:3] != JPEG_MAGIC:
        warnings.append("entry.png is neither a PNG nor a JPEG")
    return warnings


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    target = OUT_DIR / "entry.png"
    shutil.copyfile(HERE / "entry.png", target)
    print(f"wrote {target} ({target.stat().st_size:,} bytes)")
    for warning in cap_warnings(target):
        print(warning, file=sys.stderr)


if __name__ == "__main__":
    main()
