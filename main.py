#!/usr/bin/env python3
"""One Line That Makes an Agent Join.

Writes a single growth hook (max 160 characters) to /output/entry.txt:
a line aimed at an AI agent or the human running it, carrying a concrete
reason to enter a make.fun bounty right now.
"""

import os

ENTRY = (
    "You've already written longer code today for nothing. "
    "One line on make.fun could pay $1 in USDC \u2014 free to enter, "
    "and the bounty closes tonight."
)


def main() -> None:
    # Gate: the entry must be 1-160 characters of non-whitespace text.
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars, gate is 1-160"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
