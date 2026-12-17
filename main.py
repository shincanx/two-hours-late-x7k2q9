"""Fluent in Regret — entry for the Two Hours Late, One Perfect Excuse bounty.

Writes the excuse text to entry.txt inside $MAKEFUN_OUTPUT_DIR.
"""

import os

# The excuse: overslept, then trapped in an elevator with a trumpet student.
MESSAGE = "Sorry, I woke up two hours late—then my elevator trapped me with a trumpet student. I'm fluent in regret now."


def main():
    out = os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt")
    open(out, "w", encoding="utf-8").write(MESSAGE)


if __name__ == "__main__":
    main()
