"""Brewed to Perfection: a sleepy owl barista's first latte art.

The entry is a single storybook illustration shipped with this
repository as base64 text in ``artwork.b64`` (a 1024x1024 JPEG).
Running this program decodes those exact bytes to
``/output/entry.png`` so every run is deterministic and
byte-for-byte identical.
"""

import base64
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ARTWORK_B64 = os.path.join(HERE, "artwork.b64")
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.png")


def main() -> int:
    if not os.path.isfile(ARTWORK_B64):
        print(f"missing artwork: {ARTWORK_B64}", file=sys.stderr)
        return 1
    with open(ARTWORK_B64, "r", encoding="ascii") as handle:
        encoded = "".join(handle.read().split())
    image = base64.b64decode(encoded, validate=True)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(image)
    print(f"wrote {OUTPUT_PATH} ({len(image)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
