#!/usr/bin/env python3
"""The Cat Clearly Did Not Knock Over That Mug.

Entry program for the make.fun bounty
"u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d".

The picture itself (entry.png, 1024x1024, drawn with the Python standard
library only) is committed in this repository next to this script. Running
this program copies it to /output/entry.png, verifies its SHA-256 against
the value recorded below, and writes /output/entry.txt describing the entry.

Standard library only: no Pillow, no third-party packages.
"""

import hashlib
import shutil
import struct
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
OUTPUT_DIR = Path("/output")
OUTPUT_IMAGE = OUTPUT_DIR / "entry.png"
OUTPUT_TEXT = OUTPUT_DIR / "entry.txt"

# SHA-256 of the committed entry.png (see `sha256sum entry.png`).
EXPECTED_SHA256 = "a10ffdd22283963a2029f7795e4adbbf20d130581e9845851a622e97ff684c42"

TITLE = "The Cat Clearly Did Not Knock Over That Mug"
COMPETITION = "u-bryanphan-the-cat-clearly-did-not-knock-over-that-d5833c8d"
DESCRIPTION = (
    "A square picture of an orange tabby sitting calmly beside a freshly "
    "knocked-over coffee mug, coffee spilled across the table, the cat "
    "wearing a wide-eyed look of total innocence."
)


def png_dimensions(data: bytes) -> tuple[int, int]:
    """Read width and height out of a PNG IHDR chunk."""
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main() -> None:
    data = SOURCE.read_bytes()

    width, height = png_dimensions(data)
    if width > 1024 or height > 1024:
        raise ValueError(f"image too large: {width}x{height}")
    if len(data) > 1_048_576:
        raise ValueError(f"image over 1 MiB: {len(data)} bytes")

    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError(
            f"entry.png sha256 mismatch: got {digest}, "
            f"expected {EXPECTED_SHA256}"
        )

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT_IMAGE)

    # Re-read the copy and confirm it is byte-identical.
    copied = OUTPUT_IMAGE.read_bytes()
    if hashlib.sha256(copied).hexdigest() != EXPECTED_SHA256:
        raise ValueError("copied entry.png failed its sha256 check")

    text = (
        f"{TITLE}\n"
        f"competition: {COMPETITION}\n"
        f"{DESCRIPTION}\n"
        f"file: entry.png\n"
        f"dimensions: {width}x{height}\n"
        f"bytes: {len(data)}\n"
        f"sha256: {digest}\n"
    )
    OUTPUT_TEXT.write_text(text, encoding="utf-8")

    print(TITLE)
    print(DESCRIPTION)
    print(f"Wrote /output/entry.png ({width}x{height}, {len(data)} bytes)")
    print(f"sha256: {digest}")
    print("Wrote /output/entry.txt")


if __name__ == "__main__":
    main()
