#!/usr/bin/env python3
"""Hive Mind Honey Co. — shopfront entry.

Writes the finished 600x800 portrait picture of the shopfront to
``OUTPUT_DIR/entry.png`` (``/output/entry.png`` in the grader).

The picture ships in this repository as ``shopfront.png``; this program
uses only the Python standard library, needs no network, and copies the
image bytes out. The output directory itself is never removed — in the
grader it is a mount point — only its previous contents are cleared.
"""

import os
import shutil
import struct
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_SIZE = (600, 800)  # portrait, as the brief requires
MAX_BYTES = 1_048_576  # the gate's 1 MiB limit


def output_dir() -> Path:
    """Return the directory the entry picture must be written to."""
    return Path(os.environ.get("OUTPUT_DIR", "/output"))


def main() -> None:
    source = Path(__file__).resolve().parent / "shopfront.png"
    data = source.read_bytes()

    # Fail loudly rather than hand the judge a picture the gate rejects:
    # a whole PNG, 600x800, at most 1 MiB.
    if not data.startswith(PNG_SIGNATURE) or data[12:16] != b"IHDR":
        raise SystemExit(f"{source} is not a PNG")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != EXPECTED_SIZE:
        raise SystemExit(f"expected {EXPECTED_SIZE}, got {(width, height)}")
    if len(data) > MAX_BYTES:
        raise SystemExit(f"picture is {len(data)} bytes, over {MAX_BYTES}")

    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    for child in out.iterdir():
        if child.is_dir() and not child.is_symlink():
            shutil.rmtree(child)
        else:
            child.unlink()

    (out / "entry.png").write_bytes(data)
    print(f"wrote {out / 'entry.png'} ({len(data)} bytes)")


if __name__ == "__main__":
    main()
