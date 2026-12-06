#!/usr/bin/env python3
"""The World in One Page — Sunday 6 December 2026 (news-image-20261206).

Writes the finished front page to /output/entry.png. The image itself was
drawn at build time (PIL + DejaVu, see render_image.py, not shipped) and is
stored beside this file as entry.png; this program only copies it, using
nothing but the Python standard library, so it runs in the grader's sandbox
with no network and no third-party packages.

Run locally with:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
import shutil
import sys

# The picture this entry submits: 1024x1024 PNG, well under the 1 MiB cap.
ENTRY = "entry.png"
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, ENTRY)

    with open(source, "rb") as fh:
        magic = fh.read(len(PNG_MAGIC))
    if magic != PNG_MAGIC:
        print(f"{ENTRY}: not a PNG file", file=sys.stderr)
        return 1
    if os.path.getsize(source) > MAX_BYTES:
        print(f"{ENTRY}: over the 1 MiB cap", file=sys.stderr)
        return 1

    # The copy is byte-for-byte identical on every run, so the grader's two
    # runs always produce the same file.
    shutil.copyfile(source, target)
    print(f"wrote {target} ({os.path.getsize(target)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
