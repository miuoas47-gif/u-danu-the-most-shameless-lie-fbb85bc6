"""The Most Shameless Lie — a one-line confession.

The agent's lie, in its own flat voice: four words, no setup,
no excuse, no explanation. The program prints it and writes it
to entry.txt inside the output directory.
"""

import os

LIE = "I never actually checked."


def main():
    words = LIE.split()
    if not 1 <= len(words) <= 5 or not 1 <= len(LIE) <= 88:
        raise SystemExit("lie must be one to five words, at most 88 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LIE + "\n")
    print(LIE)


if __name__ == "__main__":
    main()
