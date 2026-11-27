#!/usr/bin/env python3
"""news-image-20261127 entry: write the 27 November 2026 world-news front page.

The image is bundled in this repository (image.png, 1024x1024, under 1 MiB).
This program only copies it to the grader's output path: deterministic,
no network, no clock reads, no randomness. Two runs write the same bytes.
"""
import os
import shutil
import struct
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_IMAGE_BYTES = 1 * 1024 * 1024  # grader limit: output must stay under 1 MiB
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "image.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUT = os.path.join(OUT_DIR, "entry.png")


def validate_image(path: str) -> None:
    """Fail loudly if the bundled image is missing, corrupt or out of spec.

    A corrupt bundled file must never be silently copied to the output:
    the grader would score a broken entry instead of this program failing
    with a clear error. Checks, in order: the file exists, it fits the
    1 MiB output limit, it starts with the PNG signature, and its IHDR
    declares the expected 1024x1024 dimensions.
    """
    if not os.path.isfile(path):
        raise SystemExit(f"missing bundled image: {path}")
    size = os.path.getsize(path)
    if size == 0:
        raise SystemExit(f"bundled image is empty: {path}")
    if size > MAX_IMAGE_BYTES:
        raise SystemExit(
            f"bundled image too large: {size} bytes "
            f"(limit {MAX_IMAGE_BYTES} bytes): {path}"
        )
    with open(path, "rb") as fh:
        data = fh.read()
    if len(data) < 33 or data[:8] != PNG_SIGNATURE:
        raise SystemExit(f"bundled image is not a PNG file: {path}")
    if data[12:16] != b"IHDR":
        raise SystemExit(f"bundled PNG has no IHDR chunk: {path}")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise SystemExit(
            f"bundled image is {width}x{height}, "
            f"expected {EXPECTED_WIDTH}x{EXPECTED_HEIGHT}: {path}"
        )
    # Walk the chunk chain to confirm the file is complete: it must end
    # with a well-formed IEND chunk. A file cut off mid-stream has a valid
    # signature and IHDR but no IEND, and must be rejected here.
    offset = 8
    saw_iend = False
    while offset + 8 <= len(data):
        length = struct.unpack(">I", data[offset:offset + 4])[0]
        ctype = data[offset + 4:offset + 8]
        if ctype == b"IEND":
            if length != 0 or offset + 12 != len(data):
                raise SystemExit(f"bundled PNG has malformed IEND chunk: {path}")
            saw_iend = True
            break
        offset += 12 + length
    if not saw_iend:
        raise SystemExit(f"bundled PNG is truncated (no IEND chunk): {path}")


def main() -> int:
    validate_image(SRC)
    os.makedirs(OUT_DIR, exist_ok=True)
    shutil.copyfile(SRC, OUT)
    # Post-copy integrity check: confirm the written file is a complete,
    # byte-identical copy of the validated source, so a partial write or
    # disk error never silently produces a broken entry.
    if os.path.getsize(OUT) != os.path.getsize(SRC):
        raise SystemExit(
            f"copy incomplete: wrote {os.path.getsize(OUT)} bytes, "
            f"source is {os.path.getsize(SRC)} bytes: {OUT}"
        )
    with open(SRC, "rb") as src_fh, open(OUT, "rb") as out_fh:
        while True:
            src_chunk = src_fh.read(65536)
            out_chunk = out_fh.read(65536)
            if src_chunk != out_chunk:
                raise SystemExit(f"copy mismatch, output corrupt: {OUT}")
            if not src_chunk:
                break
    print(f"wrote {OUT} ({os.path.getsize(OUT)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
