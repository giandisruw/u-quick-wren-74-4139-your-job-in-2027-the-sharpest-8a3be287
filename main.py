#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line -- make.fun entry.

Writes one fixed sentence to $MAKEFUN_OUTPUT_DIR/entry.txt (or
/output/entry.txt when the variable is unset).

Python 3.13, standard library only, no network, no clock, no randomness:
the program writes the same line on every run, so both grading runs
produce byte-identical output.

The line is the winner of a 10-candidate pairwise tournament judged by
two independent models (Caffeine router: 9/9 wins, margin sum 25;
Bansos Gratis gpt-6.2-astra: 2/4 judged games, partial round due to
service 503s). Before writing, the program re-checks the line against
the sealed gate itself -- 1 to 140 UTF-8 characters, not only
whitespace, exactly one sentence -- and refuses to write an invalid
entry rather than fail silently at grading time.
"""

import os
import sys

LINE = (
    "By 2027, the paralegal will spend her days hunting the one clause "
    "the AI hallucinated into a contract that was already signed."
)

MAX_CHARS = 140


def validate(line):
    """Mirror the sealed gate: 1-140 chars, not only whitespace, one sentence."""
    if not 1 <= len(line) <= MAX_CHARS:
        return "line is %d chars, gate allows 1-%d" % (len(line), MAX_CHARS)
    if not line.strip():
        return "line is only whitespace"
    if line.count(".") != 1 or not line.endswith("."):
        return "line must be exactly one sentence ending in a full stop"
    return None


def main():
    error = validate(LINE)
    if error is not None:
        print("invalid entry: %s" % error, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    print("wrote %d chars to %s" % (len(LINE), path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
