"""Late Again: Funniest One-Line Excuse — make.fun entry.

Writes the final one-line excuse to entry.txt in the output directory.
"""

import os

LINE = "I left on time; my neighbour's goose held the driveway hostage for forty minutes."

# Gate: exactly one line, at most 140 characters.
assert "\n" not in LINE and len(LINE) <= 140, "entry violates the one-line gate"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
