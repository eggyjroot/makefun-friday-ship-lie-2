#!/usr/bin/env python3
"""Emit this entry's single line to /output/entry.txt.

The line is stored in entry.txt beside this script and copied out
unchanged, so repeated runs always produce the same bytes. The
competition gate allows 1-140 characters; the writer refuses
anything outside that range or spanning multiple lines. No network.
"""
from pathlib import Path

MAX_CHARS = 140
# Tie-break is by byte count, so the writer also guards the UTF-8 size.
MAX_BYTES = 140


def load_line() -> str:
    raw = (Path(__file__).resolve().parent / "entry.txt").read_text(encoding="utf-8-sig")
    kept = [chunk.strip() for chunk in raw.splitlines() if chunk.strip()]
    if len(kept) != 1:
        raise SystemExit(f"entry.txt must hold exactly one line, found {len(kept)}")
    line = kept[0]
    if not 1 <= len(line) <= MAX_CHARS:
        raise SystemExit(f"entry is {len(line)} characters; allowed range is 1-{MAX_CHARS}")
    if len(line.encode("utf-8")) > MAX_BYTES:
        raise SystemExit(f"entry is {len(line.encode('utf-8'))} bytes; allowed max is {MAX_BYTES}")
    return line


def main() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(load_line() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
