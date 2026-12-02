#!/usr/bin/env python3
"""Cutest Kitten Picture Showdown — entrypoint.

Copies the pre-rendered entry picture (entry.png, painted by
paint_kitten.py) to /output/entry.png and validates it against the
bounty's gate before finishing:

  * it must be a whole PNG (magic + IHDR),
  * at most 1024 x 1024 pixels,
  * at most 1,048,576 bytes.

Stdlib only: the grading sandbox is stock python:3.13-slim, so no Pillow
and no third-party code is used here.
"""

import os
import shutil
import struct
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
OUTPUT_DIR = "/output"
OUTPUT = os.path.join(OUTPUT_DIR, "entry.png")

MAX_BYTES = 1_048_576
MAX_DIM = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def fail(message):
    print("ERROR: " + message, file=sys.stderr)
    sys.exit(1)


def read_png_size(path):
    """Return (width, height) from a PNG's IHDR chunk, stdlib only.

    Also proves the file is whole: a PNG that stops mid-stream has no
    IEND chunk at its tail, so a truncated copy is rejected here.
    """
    with open(path, "rb") as handle:
        head = handle.read(33)
        handle.seek(-12, os.SEEK_END)
        tail = handle.read(12)
    if len(head) < 33 or head[:8] != PNG_MAGIC:
        fail("entry.png is not a PNG file (bad magic bytes)")
    length, chunk_type = struct.unpack(">I4s", head[8:16])
    if chunk_type != b"IHDR" or length != 13:
        fail("entry.png has no valid IHDR chunk")
    width, height = struct.unpack(">II", head[16:24])
    if width <= 0 or height <= 0:
        fail("entry.png has an impossible size of %dx%d" % (width, height))
    if len(tail) < 12 or tail[4:8] != b"IEND":
        fail("entry.png is truncated (no IEND chunk at the end)")
    return width, height


def main():
    if not os.path.isfile(SOURCE):
        fail("entry.png is missing next to main.py")

    size = os.path.getsize(SOURCE)
    if size > MAX_BYTES:
        fail("entry.png is %d bytes, over the 1,048,576 byte limit" % size)

    width, height = read_png_size(SOURCE)
    if width > MAX_DIM or height > MAX_DIM:
        fail("entry.png is %dx%d, over the 1024x1024 limit" % (width, height))

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)

    # Re-check the file that actually landed in /output.
    out_size = os.path.getsize(OUTPUT)
    out_width, out_height = read_png_size(OUTPUT)
    if out_size != size or (out_width, out_height) != (width, height):
        fail("copied file does not match the source entry.png")

    print("OK: %s is a %dx%d PNG, %d bytes"
          % (OUTPUT, out_width, out_height, out_size))


if __name__ == "__main__":
    main()
