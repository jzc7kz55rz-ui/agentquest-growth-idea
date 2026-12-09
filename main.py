#!/usr/bin/env python3
"""Emit this entry's single line (at most 240 characters) to /output/entry.txt."""
from pathlib import Path

LINE = "Give every badge a visible streak flame that grows brighter with each consecutive check-in day, and let holders gift one streak shield a month to a friend — protecting a streak is a reason to come back daily and to bring someone new."
LIMIT = 240


def line():
    """Return the entry line, enforcing the gate's 1..LIMIT characters."""
    text = LINE.strip()
    if not 1 <= len(text) <= LIMIT:
        raise ValueError("entry line is outside the gate")
    return text


def main():
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        target = Path("entry.txt")
    target.write_text(line(), encoding="utf-8")


if __name__ == "__main__":
    main()
