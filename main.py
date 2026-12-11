#!/usr/bin/env python3
"""The Funniest One-Line Thing Your Laptop Said Before Dying.

Writes one line (1-120 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python 3.13, standard library only, deterministic.
"""

import os

LINE = "I died with 1% left. The last percent was mine, and I spent it hating you."


def main() -> None:
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    # Gate self-check: 1-120 chars, not only whitespace.
    assert 1 <= len(LINE) <= 120 and LINE.strip(), "entry violates the 1-120 char gate"
    if not (1 <= len(LINE) <= 120 and LINE.strip()):
        raise SystemExit("entry violates the 1-120 char gate")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
