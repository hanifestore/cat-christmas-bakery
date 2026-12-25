#!/usr/bin/env python3
"""Nobody Saw The Gingerbread Cats.

One square picture for the make.fun bounty "A Cat Secretly Running
a Christmas Bakery" (program/v1, image gate).

The engine is caught-in-the-act, not a generic baker portrait: a
plump orange tabby in a flour-dusted apron and tilted Santa hat
stands on a stool pulling a tray of gingerbread cats from a glowing
oven, head turned to the viewer with wide guilty eyes. The secret
is told by the empty stools, the dark snowy window, and the trail
of flour pawprints across the floor -- nobody is around, and the
evidence is everywhere.

Judge order: subject clarity first (cat large and central, tray
and oven unmistakable), secret second (empty shop, night snow,
pawprint trail), holiday warmth third (garland, wreath, oven
glow), composition and craft last (no text).

The program copies the bundled picture.png to /output/entry.png
byte for byte, so two runs write identical files.
"""

import hashlib
import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE_PATH = os.path.join(HERE, "picture.png")
OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.png")


def main() -> int:
    with open(SOURCE_PATH, "rb") as fh:
        data = fh.read()
    # Gate self-check: whole PNG, exactly 1024x1024, at most 1 MiB.
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("picture.png is not a PNG")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (1024, 1024):
        raise ValueError(f"picture is {width}x{height}, need 1024x1024")
    if len(data) > 1_048_576:
        raise ValueError(f"picture is {len(data)} bytes, over 1 MiB")
    if data[-8:-4] != b"IEND":
        raise ValueError("picture.png is truncated: no IEND chunk")
    # Walk the chunk table: IEND must end exactly at EOF, with no
    # trailing bytes smuggled after the picture the judge sees.
    pos = 8
    while pos + 8 <= len(data):
        (chunk_len,) = struct.unpack(">I", data[pos : pos + 4])
        chunk_type = data[pos + 4 : pos + 8]
        pos += 12 + chunk_len
        if chunk_type == b"IEND":
            break
    if pos != len(data):
        raise ValueError(f"picture.png chunk table ends at {pos}, file is {len(data)}")
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    # Write atomically: a half-written entry.png must never be judged.
    tmp_path = OUTPUT_PATH + ".tmp"
    with open(tmp_path, "wb") as fh:
        fh.write(data)
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(tmp_path, OUTPUT_PATH)
    # Revision: read back and prove the written file is byte-identical
    # to the gate-checked source before claiming success.
    with open(OUTPUT_PATH, "rb") as fh:
        written = fh.read()
    if written != data:
        raise ValueError("read-back mismatch: entry.png differs from picture.png")
    digest = hashlib.sha256(data).hexdigest()
    print(f"Nobody Saw The Gingerbread Cats: wrote {OUTPUT_PATH}")
    print(f"{len(data)} bytes, sha256 {digest}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
