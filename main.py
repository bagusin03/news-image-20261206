#!/usr/bin/env python3
"""news-image-20261206 entry (Python 3.13, standard library only).

The front page was drawn in this session (build_image.py, PIL + DejaVu
fonts) and is shipped beside this program as entry.png: a one-page
newspaper front page summing up the world news of Sunday 6 December 2026
— Gambia's election as lead, plus Israel, Fujian, Waltz and the Hormuz
F-16 rescue. This program only copies it to the output directory, so
both runs write identical bytes.

Run locally with:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import hashlib
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def png_size(path):
    with open(path, "rb") as fh:
        head = fh.read(33)
    if head[:8] != b"\x89PNG\r\n\x1a\n" or head[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    size = png_size(SRC)
    if size is None:
        print("entry.png is not a PNG", file=sys.stderr)
        return 1
    if size[0] > MAX_SIDE or size[1] > MAX_SIDE:
        print(f"entry.png is {size[0]}x{size[1]} "
              f"(max {MAX_SIDE}x{MAX_SIDE})", file=sys.stderr)
        return 1
    if os.path.getsize(SRC) > MAX_BYTES:
        print("entry.png is over 1 MiB", file=sys.stderr)
        return 1
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dest)
    if sha256(dest) != sha256(SRC):
        print("copy mismatch: output differs from shipped entry.png",
              file=sys.stderr)
        return 1
    print(f"wrote {dest} ({size[0]}x{size[1]}, "
          f"{os.path.getsize(dest)} bytes, sha256 {sha256(dest)[:16]}...)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
