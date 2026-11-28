#!/usr/bin/env python3
"""Entry point for the news-image-20261127 grader run.

Copies the repo's entry.png into $MAKEFUN_OUTPUT_DIR and validates the
output: PNG header, 1024x1024 dimensions, size <= 1 MiB. Standard library
only; it never regenerates anything and never writes into the working
directory.
"""
import os
import shutil
import struct
import sys

MAX_BYTES = 1024 * 1024


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    with open(dst, "rb") as fh:
        data = fh.read()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        print("output is not a PNG", file=sys.stderr)
        return 1
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (1024, 1024):
        print(f"bad dimensions: {width}x{height}", file=sys.stderr)
        return 1
    if len(data) > MAX_BYTES:
        print(f"output too large: {len(data)} bytes", file=sys.stderr)
        return 1
    print(f"ok: entry.png {width}x{height}, {len(data)} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
