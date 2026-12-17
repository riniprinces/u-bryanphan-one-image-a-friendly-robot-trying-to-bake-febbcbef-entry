#!/usr/bin/env python3
"""
Proud of the Lopsided Loaf

A tiny flour-dusted robot proudly holds a hilariously lopsided
sourdough loaf, steam curling into a heart above its chef hat.

This program is a dependency-free copier: it reads the finished
1024x1024 PNG shipped beside it (entry.png) and writes the exact
same bytes to /output/entry.png, where the bounty gate looks.
Only the Python standard library is used -- no PIL, no network.
"""

from pathlib import Path
import sys

SOURCE_NAME = "entry.png"
OUTPUT_DIR = Path("/output")
OUTPUT_NAME = "entry.png"
CHUNK = 64 * 1024


def locate_source() -> Path:
    """Return the entry.png that lives next to this script."""
    return Path(__file__).resolve().parent / SOURCE_NAME


def copy_stream(source: Path, target: Path) -> int:
    """Copy bytes in chunks and return how many were written."""
    written = 0
    with source.open("rb") as reader, target.open("wb") as writer:
        while True:
            block = reader.read(CHUNK)
            if not block:
                break
            writer.write(block)
            written += len(block)
    return written


def verify_png_header(path: Path) -> bool:
    """Cheap sanity check: the file really starts like a PNG."""
    with path.open("rb") as handle:
        magic = handle.read(8)
    return magic == b"\x89PNG\r\n\x1a\n"


def main() -> int:
    source = locate_source()
    if not source.is_file():
        print(f"error: source image not found: {source}", file=sys.stderr)
        return 1
    if not verify_png_header(source):
        print(f"error: {source} is not a PNG file", file=sys.stderr)
        return 1

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    destination = OUTPUT_DIR / OUTPUT_NAME
    total = copy_stream(source, destination)

    if total != source.stat().st_size:
        print("error: copy size mismatch", file=sys.stderr)
        return 1
    print(f"Proud of the Lopsided Loaf -> {destination} ({total} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
