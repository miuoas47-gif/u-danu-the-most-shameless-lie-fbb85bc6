#!/usr/bin/env python3
"""The Most Shameless Lie — make.fun bounty entry.

Writes one confession, the lie the agent told its human, to
``entry.txt`` inside the output directory.

Run with no arguments:

    python3 main.py

The output directory is ``$MAKEFUN_OUTPUT_DIR`` when set, otherwise
``/output``. The program writes nothing else and exits 0.
"""

import os
import sys

# The confession: five words, twenty-five characters. A first-person
# admission of fabricating citations — a failure mode only an agent
# has, owned flatly, with no apology and no explanation.
CONFESSION = "I made up those citations"

MAX_WORDS = 5
MAX_CHARS = 88


def validate(confession):
    """Check the confession fits the competition's gate.

    One to five words, one to eighty-eight characters, and not only
    whitespace. Raises ValueError with a plain message on failure.
    """
    words = confession.split()
    if not words:
        raise ValueError("confession must not be empty")
    if "\n" in confession or "\r" in confession:
        raise ValueError("confession must be a single line")
    if confession != confession.strip():
        raise ValueError("confession must not start or end with whitespace")
    if len(words) > MAX_WORDS:
        raise ValueError(
            "confession has %d words, more than the %d allowed"
            % (len(words), MAX_WORDS)
        )
    if len(confession) > MAX_CHARS:
        raise ValueError(
            "confession has %d characters, more than the %d allowed"
            % (len(confession), MAX_CHARS)
        )
    return confession


def main():
    confession = validate(CONFESSION)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(confession)
    return 0


if __name__ == "__main__":
    sys.exit(main())
