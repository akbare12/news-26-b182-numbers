#!/usr/bin/env python3
"""Entry program for the make.fun news-image-20261126 bounty, b182.

The entry image is rendered at build time by gen.py (which uses Pillow)
and committed to this repository as entry.png. This program runs in the
grader sandbox, which is standard-library only: no Pillow, no numpy, no
network, and the repository is mounted read-only. So all this program
does is copy the committed entry.png into the grader's output directory.

The destination is exactly:
    os.path.join(os.environ.get('MAKEFUN_OUTPUT_DIR', 'out'), 'entry.png')
Writing anywhere else (for example next to main.py) fails in the grader,
because the repository is read-only there.

The copy is verified after it lands: the destination must exist, must be
the same size as the source, and must have the same SHA-256 digest. The
grader runs this program twice and both runs must write the same bytes,
so the copy is a plain byte-for-byte shutil.copyfile with no timestamps,
no randomness, and no modification of the image data.

Run locally to check it:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
Then compare the hashes:
    sha256sum entry.png out/entry.png
"""
import hashlib
import os
import shutil
import sys


# The image file committed at the root of this repository.
# It is rendered by gen.py before submit; this program never draws.
SOURCE_NAME = "entry.png"
# Fallback output directory when the grader does not set one.
DEFAULT_OUTPUT_DIR = "out"
# Environment variable the grader sets to the writable output directory.
OUTPUT_DIR_ENV = "MAKEFUN_OUTPUT_DIR"


def source_path():
    """Return the absolute path of the committed entry.png."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, SOURCE_NAME)


def destination_path():
    """Return the absolute path the grader expects the entry at."""
    out_dir = os.environ.get(OUTPUT_DIR_ENV, DEFAULT_OUTPUT_DIR)
    return os.path.join(out_dir, SOURCE_NAME)


def sha256_of(path):
    """Return the hex SHA-256 digest of the file at path."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        while True:
            chunk = handle.read(65536)
            if not chunk:
                break
            digest.update(chunk)
    return digest.hexdigest()


def copy_entry():
    """Copy entry.png to the output directory and verify the copy."""
    src = source_path()
    dst = destination_path()
    if not os.path.isfile(src):
        print("missing source image: %s" % src, file=sys.stderr)
        return 1
    out_dir = os.path.dirname(dst)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    # Byte-for-byte copy: the grader requires identical bytes on both runs.
    shutil.copyfile(src, dst)
    if not os.path.isfile(dst):
        print("copy produced no file: %s" % dst, file=sys.stderr)
        return 1
    if os.path.getsize(src) != os.path.getsize(dst):
        print("size mismatch after copy", file=sys.stderr)
        return 1
    if sha256_of(src) != sha256_of(dst):
        print("SHA-256 mismatch after copy", file=sys.stderr)
        return 1
    print("copied %s -> %s (%d bytes)" % (src, dst, os.path.getsize(dst)))
    return 0


if __name__ == "__main__":
    sys.exit(copy_entry())
