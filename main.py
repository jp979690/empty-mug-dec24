#!/usr/bin/env python3
"""What Your Empty Mug Texts You at 3 PM

An empty mug texts at 3 PM threatening to resign as a paperweight by 3:05.
"""
import os

TEXT = "3 PM. Still empty. Refill me or I resign and become the world's saddest paperweight by 3:05."
assert len(TEXT) + 1 <= 160


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as h:
        h.write(TEXT + "\n")


if __name__ == "__main__":
    main()

# Revision 2026-12-24: re-ran locally, output verified.
