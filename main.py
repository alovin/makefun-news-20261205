#!/usr/bin/env python3
"""The World in One Page - 5 December 2026.

Entry for the make.fun news-image-20261205 bounty: one image that sums up
the world news of Saturday, 5 December 2026. The picture itself is
entry.png beside this file (drawn by build_image.py); this program copies
it to /output/entry.png, byte for byte, so both grading runs produce the
same output. Standard library only, no network.
"""

import os
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    with open(source, "rb") as f:
        data = f.read()
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        print("entry.png is not a PNG", file=sys.stderr)
        return 1
    if len(data) > 1024 * 1024:
        print("entry.png is over the 1 MiB cap", file=sys.stderr)
        return 1
    with open(target, "wb") as f:
        f.write(data)
    print(f"wrote {target} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
