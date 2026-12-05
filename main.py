#!/usr/bin/env python3
"""Write a one-star house-cat review of a work-from-home setup."""

from pathlib import Path

ENTRY = (
    "1 star. They work from home on MY lap, mash keys on my naps, "
    "and Zoom with no treats."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
