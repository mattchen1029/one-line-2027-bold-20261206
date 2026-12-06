#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, checkable prediction about Bitcoin and AI in 2027
to /output/entry.txt (or $OUTPUT_DIR/entry.txt for local testing).

The line must satisfy the competition gate: UTF-8 text, 1 to 180
characters, not only whitespace, a single line. The program validates
the line before writing and verifies the file it wrote byte for byte.

Usage:
    python3 main.py            # write /output/entry.txt
    python3 main.py --check    # validate only, write nothing
"""

import os
import re
import sys
from pathlib import Path

# The prediction: names Bitcoin, AI and 2027; commits to a falsifiable
# price threshold on a fixed date plus a concrete, checkable event
# (an AI lab holding BTC on its balance sheet and spending it).
PREDICTION = (
    "By 31 December 2027, Bitcoin closes above $250,000 \u2014 and an AI lab "
    "holds BTC on its balance sheet, paying part of its compute bill in Bitcoin."
)

MAX_CHARS = 180
REQUIRED_TOKENS = ("Bitcoin", "AI", "2027")


def validate(line: str) -> list[str]:
    """Return a list of problems with the line; empty means it passes."""
    problems: list[str] = []
    if not line or not line.strip():
        problems.append("prediction is empty or only whitespace")
        return problems
    if len(line) > MAX_CHARS:
        problems.append(f"prediction is {len(line)} chars, over {MAX_CHARS}")
    if line != line.strip():
        problems.append("prediction has leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        problems.append("prediction must be a single line")
    if "  " in line:
        problems.append("prediction has a double space")
    for token in REQUIRED_TOKENS:
        if token not in line:
            problems.append(f"prediction must name {token}")
    # The judge rewards concrete, falsifiable claims: require a number
    # (price threshold) and a dated anchor inside 2027.
    if not re.search(r"\$\d[\d,]*", line):
        problems.append("prediction has no concrete price threshold")
    if not re.search(r"\b\d{1,2} \w+ 2027\b", line):
        problems.append("prediction has no dated anchor in 2027")
    return problems


def write_entry(line: str) -> Path:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8")
    # Read back and verify byte for byte: what the grader reads must be
    # exactly the validated line plus the trailing newline.
    written = target.read_text(encoding="utf-8")
    if written != line + "\n":
        raise RuntimeError(f"read-back mismatch in {target}")
    return target


def main(argv: list[str]) -> int:
    problems = validate(PREDICTION)
    if problems:
        for problem in problems:
            print(f"invalid: {problem}", file=sys.stderr)
        return 1
    if "--check" in argv:
        print(f"valid: {len(PREDICTION)} chars")
        return 0
    target = write_entry(PREDICTION)
    print(f"wrote {len(PREDICTION)} chars to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
