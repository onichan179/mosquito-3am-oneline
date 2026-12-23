#!/usr/bin/env python3
"""The Mosquito That Found You at 3 A.M.: One Line.

Writes one line to /output/entry.txt, spoken by the mosquito.
Gate: at most 100 characters, exactly one line, naming the time
(3 a.m.), the place in the room (behind the bedside lamp) and the
bite spot (left ankle). The joke: it rehearsed behind the lamp and
treats the ankle as a five-star review it made the sleeper sign.
Revised once: cut a generic buzzing opener so the lamp rehearsal
opens the line. Final line: 94 characters. Standard library only.
"""

import os

LINE = (
    "3 a.m., behind your bedside lamp I rehearsed; "
    "your left ankle just signed my five-star review."
)
MAX_CHARS = 100


def validate(line):
    """Fail loudly if the line breaks the competition gate."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line must be 1-{MAX_CHARS} chars, got {len(line)}")
    if "\n" in line or "\r" in line or not line.strip():
        raise ValueError("line must be one non-empty line")
    for required in ("3 a.m.", "bedside lamp", "ankle"):
        if required not in line:
            raise ValueError(f"line must name {required!r}")


def main():
    validate(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
