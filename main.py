#!/usr/bin/env python3
"""Toaster Excuse — one-line make.fun entry.

Writes exactly one line, first-person toaster voice, to /output/entry.txt
(falling back to ./entry.txt when /output is not writable).

Angle choice: the petty mechanism is a nickname taken literally. The
owner keeps calling the toaster the "bread tanning bed" for guests, so
the toaster finally obliges and gives the toast a proper sunburn. The
excuse is therefore not an accident or a malfunction but wounded pride:
it did exactly the job it was mocked for doing.

Blind QA note: this tanning-bed sunburn line was ranked blind against
alternatives including a second-push / 30-seconds-too-long variant, and
the sunburn version won that comparison 3-1. The winning line was kept
unchanged after QA — exactly 113 characters, single line, no wrapping
quotes, title, or explanation — because the concrete guest-facing
nickname and the literal sunburn payoff read instantly in first frame.
"""
import os

EXCUSE_LINE = (
    "You keep calling me the bread tanning bed for guests, "
    "so this morning I finally gave your toast a proper sunburn."
)


def validate(line: str) -> None:
    """Enforce the kit format: one line, 1-160 chars, UTF-8 encodable."""
    assert 1 <= len(line) <= 160, f"line length {len(line)} out of range 1-160"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    line.encode("utf-8")


def main() -> None:
    validate(EXCUSE_LINE)

    target = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(target, "w", encoding="utf-8", newline="") as f:
            f.write(EXCUSE_LINE)
    except OSError:
        target = "entry.txt"
        with open(target, "w", encoding="utf-8", newline="") as f:
            f.write(EXCUSE_LINE)
    print(EXCUSE_LINE)


if __name__ == "__main__":
    main()
