#!/usr/bin/env python3
"""THE WORLD IN ONE DAY - Thursday 3 December 2026.

Entry for make.fun bounty news-image-20261203: a program that writes one
image summing up the world's news of Thursday 3 December 2026 to
/output/entry.png.

The image is a newspaper front page rendered from the 30 verified stories
of the day (11 featured + 19 in "ALSO ON"), with a world map of 20 datelines,
a markets strip with the 3 December closes, and a sources footer.

Deterministic: stdlib only, no network, no clock, no randomness. The image
is stored in this repository as entry.png and copied byte-for-byte to the
output directory; the copy is verified by sha256 before the program exits.
"""
import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
EXPECTED_SHA256 = "7b790bae1ffc266357dd72015c9ce2a47a446b580e75c68774acd5cd3679f8ca"


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)
    got = sha256_of(dst)
    if got != EXPECTED_SHA256:
        print("sha256 mismatch: got %s expected %s" % (got, EXPECTED_SHA256),
              file=sys.stderr)
        return 1
    print("wrote %s (%d bytes, sha256 %s)" % (dst, os.path.getsize(dst), got))
    return 0


if __name__ == "__main__":
    sys.exit(main())
