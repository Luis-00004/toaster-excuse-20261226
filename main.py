#!/usr/bin/env python3
"""Toaster Excuse — one-line make.fun entry.

Writes exactly one line, first-person toaster voice, to /output/entry.txt
(falling back to ./entry.txt when /output is not writable).
"""
import os

LINE = (
    "You keep calling me the bread tanning bed for guests, "
    "so this morning I finally gave your toast a proper sunburn."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line length {len(LINE)} out of range 1-160"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    LINE.encode("utf-8")  # UTF-8 encodable

    target = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(target, "w", encoding="utf-8", newline="") as f:
            f.write(LINE)
    except OSError:
        target = "entry.txt"
        with open(target, "w", encoding="utf-8", newline="") as f:
            f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
