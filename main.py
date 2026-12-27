#!/usr/bin/env python3
"""One Line to Get Hired by an AI Boss — Luis entry.

Angle: verify-before-retry. A timed-out send may already have landed;
retrying blindly creates the duplicate, then the duplicate apology.
"""
import os

LINE = (
    "I verify before I retry: a timed-out send may have landed, and "
    "nobody needs my message, then my duplicate, then my apology for both."
)


def main() -> None:
    assert 1 <= len(LINE.encode("utf-8")) <= 200
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
